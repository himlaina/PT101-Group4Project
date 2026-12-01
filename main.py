from SRTF import SRTF
from FCFS import FCFS
from SJF import non_preemptive_sjf as SFJ
from RoundRobin import main as RoundRobin

def lowest(summary, key):
    best_value = min(s[key] for s in summary)
    names = [s["name"] for s in summary if s[key] == best_value]
    return names, best_value

def highest(summary, key):
    worst_value = max(s[key] for s in summary)
    names = [s["name"] for s in summary if s[key] == worst_value]
    return names, worst_value

def Comparison(summary):
    if not summary:
        print("No algorithms have been run yet.")
        print("Run FCFS, SJF, SRTF, or Round Robin before viewing the comparison. \n")
        return

    print("\n" + "=" * 68)
    print("COMPARISON".center(68))
    print("=" * 68)

    print(f"{'Algorithm':<28}{'Avg TAT':<12}{'Avg WT':<12}{'Avg RT':<12}")
    print("-" * 64)
    for s in summary:
        print(f"{s['name']:<28}{s['tat']:<12.2f}{s['wt']:<12.2f}{s['rt']:<12.2f}")

    print("\nBest (lowest) average values:")
    for label, key in [("Turnaround Time", "tat"),
                ("Waiting Time", "wt"),
                ("Response Time", "rt")]:
        names, value = lowest(summary, key)
        print(f"  {label:<16}: {' / '.join(names)} ({value:.2f})")

    names, value = highest(summary, "wt")
    print(f"\nLongest average waiting time: {' / '.join(names)} ({value:.2f})")

    print("\nNotes:")
    for s in summary:
        print(f"  - {NOTES[s['key']]}")
    print("=" * 68)
    
# Program Header
summary = {}

while True:
    print("=" * 50 + "\n")
    print("Group 4 CPU Scheduling Simulation".center(50) + "\n")
    print("=" * 50 + "\n")
    print("[1] First Come First Serve (FCFS)")
    print("[2] Shortest Job First (SJF)")
    print("[3] Shortest Remaining Time First (SRTF)")
    print("[4] Round Robin (RR)")
    print("[5] Comparison")
    print("[6] Exit")
    choice = int(input("\nEnter your choice: "))
    print("\n" + "=" * 50 + "\n")
    
    if choice == 1:
        print("First Come First Serve Algorithm" .center(50), "\n")
        result = FCFS()
        summary[result["key"]] = result
        
    elif choice == 2:
        print("Shortest Job First Algorithm" .center(50), "\n")
        result = SFJ()
        summary[result["key"]] = result
        
    elif choice == 3:
        print("Shortest Remaining Time First Algorithm" .center(50), "\n")
        result = SRTF()
        summary[result["key"]] = result
        
    elif choice == 4:
        print("Round Robin Algorithm" .center(50), "\n")
        result = RoundRobin()
        summary[result["key"]] = result
        
    elif choice == 5:
        Comparison(list(summary.values()))
        
    elif choice == 6:
        print("Exiting the program.")
        break   
    
    else:
        print("Invalid choice. Please enter a number between 1 and 6.\n")