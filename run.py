import io, os, subprocess, sys, tarfile, tempfile
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
k = os.environ.get("KEY", "").strip()
if not k: sys.exit("KEY is not set")
b = open("core.bin", "rb").read(); d = tempfile.mkdtemp()
with tarfile.open(fileobj=io.BytesIO(AESGCM(bytes.fromhex(k)).decrypt(b[:12], b[12:], None))) as t: t.extractall(d, filter="data")
q = dict(stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
subprocess.run(["sh", d + "/setup.sh"], check=True, **q)
sys.exit(subprocess.run([sys.executable, d + "/main.py", d + "/work", os.path.abspath("state.bin"), os.path.abspath("out"), *sys.argv[1:]]).returncode)
