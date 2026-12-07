import os

ENTRY = "print('public:',pow(5,9,47),pow(5,13,47),'shared secret:',pow(pow(5,9,47),13,47))"

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
with open(out_dir + "/entry.txt", "w") as f:
    f.write(ENTRY)
