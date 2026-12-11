"""Sobe o server pack com todos os mods e confere que ele inicia sem erro. Também mede tempo de carga e memória.

Roda numa cópia do server pack (o dist/server-<versão> não é tocado). Falha se o servidor cair, estourar o tempo
ou o log tiver erro de carregamento de mod. Erros comuns de runtime (ERROR no log) só são listados como aviso.

Uso: python tools/smoke_test.py [--server DIR] [--xmx 6G] [--timeout 900] [--idle 30] [--keep]
     (sem --server usa dist/server-<versão do manifest>; se não existir, roda tools/build.sh --server)
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FATAL = re.compile(r'Mod loading has failed|Failed to load mod|Missing or unsupported mandatory dependencies|'
                   r'Could not execute entrypoint|Crash report saved|Encountered an unexpected exception|'
                   r'Exception in server tick loop|Failed to start the minecraft server')


def rss_peak_mb(pid):
    try:
        for line in open(f'/proc/{pid}/status'):
            if line.startswith('VmHWM:'):
                return int(line.split()[1]) // 1024
    except OSError:
        pass
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--server')
    ap.add_argument('--xmx', default='6G')
    ap.add_argument('--timeout', type=int, default=900)
    ap.add_argument('--idle', type=int, default=30)
    ap.add_argument('--keep', action='store_true')
    args = ap.parse_args()

    ver = json.load(open(os.path.join(ROOT, 'pack', 'manifest.json'), encoding='utf-8'))['version']
    src = os.path.abspath(args.server or os.path.join(ROOT, 'dist', f'server-{ver}'))
    if not os.path.isdir(os.path.join(src, 'mods')):
        subprocess.run([os.path.join(ROOT, 'tools', 'build.sh'), '--server'], cwd=ROOT, check=True)

    work = tempfile.mkdtemp(prefix='bubie-smoke-')
    run = os.path.join(work, 'server')
    # libraries/ (NeoForge) fica fora da cópia se já existir no dist, para não reinstalar toda vez
    shutil.copytree(src, run)
    mods = len([f for f in os.listdir(os.path.join(run, 'mods')) if f.endswith('.jar')])
    open(os.path.join(run, 'eula.txt'), 'w').write('eula=true\n')
    open(os.path.join(run, 'user_jvm_args.txt'), 'w').write(f'-Xms1G\n-Xmx{args.xmx}\n')
    open(os.path.join(run, 'server.properties'), 'w').write(
        'view-distance=8\nsimulation-distance=6\nonline-mode=false\nlevel-seed=1\nserver-port=25599\n')
    print(f'Server pack {src}\nCópia em {run}: {mods} mods, Xmx {args.xmx}', flush=True)

    log_path = os.path.join(run, 'smoke.log')
    log = open(log_path, 'w', encoding='utf-8')
    t0 = time.time()
    proc = subprocess.Popen(['bash', 'start.sh'], cwd=run, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, errors='replace')
    done = {}

    def pump():
        for line in proc.stdout:
            log.write(line); log.flush()
            m = re.search(r'Done \(([\d.]+)s\)', line)
            if m and 'time' not in done:
                done['time'] = float(m.group(1)); done['at'] = time.time() - t0
    threading.Thread(target=pump, daemon=True).start()

    status = 'ok'
    while 'time' not in done:
        if proc.poll() is not None:
            status = f'o servidor encerrou antes de ficar pronto (código {proc.returncode})'; break
        if time.time() - t0 > args.timeout:
            status = f'não ficou pronto em {args.timeout}s'; break
        time.sleep(1)

    peak = 0
    if status == 'ok':
        end = time.time() + args.idle
        while time.time() < end and proc.poll() is None:
            peak = max(peak, rss_peak_mb(proc.pid)); time.sleep(2)
        if proc.poll() is not None:
            status = 'o servidor caiu logo depois de ficar pronto'
    if proc.poll() is None:
        peak = max(peak, rss_peak_mb(proc.pid))
        try:
            proc.stdin.write('stop\n'); proc.stdin.flush()
            proc.wait(timeout=120)
        except Exception:  # noqa: BLE001
            proc.kill()
    time.sleep(1)
    log.close()

    text = open(log_path, encoding='utf-8', errors='replace').read().splitlines()
    fatal = [l for l in text if FATAL.search(l)]
    errors = sorted({re.sub(r'^\[[^\]]*\] ', '', l)[:200] for l in text if '/ERROR]' in l})
    if fatal and status == 'ok':
        status = 'erro de carregamento no log'

    print('\n--- Resultado ---')
    print(f'Mods: {mods}')
    if done:
        print(f"Tempo até ficar pronto: {done['time']:.1f}s no log, {done['at']:.1f}s com a JVM")
    print(f'Pico de memória (RSS): {peak} MB')
    print(f'Linhas ERROR no log: {len(errors)} distintas')
    for e in errors[:15]:
        print('  ', e)
    for l in fatal[:10]:
        print('FATAL:', l[:300])
    print(f'Log completo: {log_path}')
    if not args.keep and status == 'ok':
        shutil.rmtree(work, ignore_errors=True)
        print('(cópia apagada; use --keep para manter)')
    print('RESULTADO:', 'OK' if status == 'ok' else f'FALHOU - {status}')
    return 0 if status == 'ok' else 1


sys.exit(main())
