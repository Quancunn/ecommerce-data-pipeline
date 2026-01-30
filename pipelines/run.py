from pipelines.load_raw import load
from pipelines.transform import rebuild_marts
from pipelines.checks import run_checks

def main():
    load(seed=42)
    rebuild_marts()
    out = run_checks()
    print("✅ Pipeline OK:", out["check_3"][0])

if __name__ == "__main__":
    main()
