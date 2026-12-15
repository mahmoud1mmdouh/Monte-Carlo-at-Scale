# Demo video script

Aim for a 90-second screen recording. Keep the terminal output visible. Show the run commands and the results from the course cluster.

## English narration

**Opening**

> Our project estimates pi and the integral of e to the negative x squared from zero to one using Monte Carlo sampling. We compare one serial process with six MPI ranks on the SCx61 cluster.

**Serial baseline**

Run:

```bash
python3 serial.py --samples 1000000 --seed 42
```

> The serial run processed one million samples. It estimated pi as 3.140592 and the integral as 0.746612. The measured runtime in this run was about 0.201 seconds.

**Distributed run**

Run:

```bash
mpirun --hostfile ../hostfile -n 6 python3 distributed.py --samples 1000000 --seed 42
```

> Six ranks split the samples. Each rank counts local hits, and MPI reduces the counts before rank zero prints the estimates. This run took about 0.089 seconds, around 2.25 times faster than the serial run. This is one measurement, so the timing can vary between runs.

**Debugging example**

Run:

```bash
python3 debugging_demo.py
```

> We checked how a remainder is handled when samples are divided among ranks. A simple floor division assigns only nine of ten samples across three ranks. The corrected split assigns four, three, and three, so the total remains ten.

**Close**

> The estimates are approximations, so the serial and distributed values can differ slightly. More samples usually reduce the sampling error. Every team member should be ready to explain the sampling method, work split, reduction, and timing comparison.

## Recording checklist

- Record the real terminal on the SCx61 cluster. Do not edit or stage fake terminal output.
- Show the serial result, six-rank MPI result, and debugging example.
- Keep the one-run timing caveat visible or say it aloud.
- Save the video link in the team repository README after uploading it to the team's approved video host.
