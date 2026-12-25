"""Open a place in Roblox Studio, run one Luau file in it, print its output, close that Studio again."""
import subprocess, sys, os, glob, time
def studio():
    return max(glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Roblox\Versions\*\RobloxStudioBeta.exe')), key=os.path.getmtime)
def run(place, script, timeout=100):
    out = os.path.abspath(script) + '.log'
    if os.path.exists(out): os.remove(out)
    p = subprocess.Popen([studio(), '-task', 'RunScript', '-localPlaceFile', os.path.abspath(place), '-runScriptFile',
                          os.path.abspath(script), '-outputFile', out, '-quitAfterExecution'])
    try: p.wait(timeout)
    except subprocess.TimeoutExpired: p.kill(); print('!! timed out')
    return open(out, encoding='utf8', errors='replace').read() if os.path.exists(out) else '(no output)'
if __name__ == '__main__': print(run(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 100))
