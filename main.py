# Your Wallet the Day After Payday: One Honest Line — entry for
# make.fun competition u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22
#
# Writes ONE line (<= 200 characters): the honest thing the wallet would
# say the day after payday, in its own voice, naming the exact purchases
# and bills that emptied it — to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR/entry.txt).
import os

LINE = (
    "Jumat aku diisi Rp4,2 juta, Sabtu pagi tinggal Rp87 ribu: "
    "kos Rp1,5 juta, listrik Rp320 ribu, dan ayam geprek "
    "'cuma Rp25 ribu' yang dia pesan tiga kali."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space, on a single line. Refuse to write an
# entry that would fail it instead of submitting a dead line.
if len(LINE) < 1 or len(LINE) > 200:
    raise SystemExit(f"entry line is {len(LINE)} characters, must be 1-200")
if "\n" in LINE or not LINE.strip():
    raise SystemExit("entry must be a single non-blank line")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# Read back what was written and re-check it against the gate, so a
# truncated or mangled write can never pass as a valid entry.
written = open(out_path, encoding="utf-8").read()
if written.rstrip("\n") != LINE or len(LINE) > 200:
    raise SystemExit("entry.txt does not match the validated line")
