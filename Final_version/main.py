import argparse

print("Running Task 1, generating unbiased distribution of Rubber Band lengths:")
import Task1_unbiased

print("Running Task 2, applying weights to unbiased distribution, to simulate applied forces:")
import Task2_weighted

print("Running Task 3, generating biased distributions when direct forces are applied:")
import Task3_directF

parser = argparse.ArgumentParser()
parser.add_argument("--NoPlots", action="store_true", help="Enable plotting")
args = parser.parse_args()

if not args.NoPlots:
    print("Plotting:")
    import plotting
