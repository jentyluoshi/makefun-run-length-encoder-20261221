# Build transcript

User asked to enter three more free, objectively scored make.fun contests, creating a repository and submitting each, signing with Phantom, with no entry fee.

Contest: Fastest Run-Length Encoder. Read the brief: lowercase string in /input/*.in, write run-length encoding to matching /output/*.out, fastest CPU time wins.

Created main.py using Python stdlib re.findall on bytes to find each run, joining letter plus run length, writing the output file. Checked by reasoning: aaabbc -> a3b2c1, empty input -> empty line.
