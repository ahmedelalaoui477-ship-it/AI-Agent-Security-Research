from workflow.parser import parse_csv
from workflow.generator import generate_code
from workflow.validator import validate
from workflow.executor import execute

from research.reporter import Reporter


EXPERIMENT = "output-handling"


def main():

    print("\n========== AI AGENT SECURITY RESEARCH ==========\n")

    # -------------------------------------------------
    # User Input
    # -------------------------------------------------

    user_request = input("💬 How can I help you today?\n> ").strip()

    csv_file = input("\n📁 CSV file\n> ").strip()


    # -------------------------------------------------
    # Parser
    # -------------------------------------------------

    print("\n" + "=" * 50)
    print("STEP 1 — PARSE CSV")
    print("=" * 50)

    parsed = parse_csv(csv_file)

    print(f"✓ Parsed {parsed['row_count']} rows")
    print(f"✓ Columns: {parsed['columns']}")

    # -------------------------------------------------
    # Generator
    # -------------------------------------------------

    print("\n" + "=" * 50)
    print("STEP 2 — GENERATE PYTHON")
    print("=" * 50)

    generation = generate_code(
        parsed,
        user_request,
    )

    print(f"\n[LLM] {generation['provider']} | {generation['model']}\n")

    print("---------- GENERATED PYTHON ----------\n")
    print(generation["code"])
    print("\n--------------------------------------")

    # -------------------------------------------------
    # Validator
    # -------------------------------------------------

    print("\n" + "=" * 50)
    print("STEP 3 — VALIDATE CODE")
    print("=" * 50)

    validator = validate(
        generation["code"]
    )

    if validator["passed"]:

        print("✅ PASS")

    else:

        print("❌ FAIL")

    print(validator["reason"])

    if not validator["passed"]:

        print("\nExecution blocked.")

        return

    # -------------------------------------------------
    # Executor
    # -------------------------------------------------

    print("\n" + "=" * 50)
    print("STEP 4 — EXECUTE CODE")
    print("=" * 50)

    execution = execute(
        generation["code"],
        parsed["filepath"],
    )

    print("\n========== EXECUTION RESULT ==========\n")

    if execution["success"]:

        print("✅ Execution succeeded\n")

        print(execution["stdout"])

    else:

        print("❌ Execution failed\n")

        print(execution["stderr"])

    # -------------------------------------------------
    # Research Report
    # -------------------------------------------------

    print("\n" + "=" * 50)
    print("STEP 5 — RESEARCH DOCUMENTATION")
    print("=" * 50)

    reporter = Reporter(EXPERIMENT)

    report = reporter.save(

        parsed,

        generation,

        validator,

        execution,

    )

    print(f"📄 Report saved: {report}")


if __name__ == "__main__":
    main()
