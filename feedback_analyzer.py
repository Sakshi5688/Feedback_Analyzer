from analyzer import analyze

print("\nCustomer Feedback Analyzer\nType 'exit' to quit.\n")
while True:
    try:
        feedback = input("Enter feedback: ").strip()
        if feedback.lower() == "exit":
            break
        if not feedback:
            print("Please enter some feedback.\n")
            continue
        print(analyze(feedback).model_dump_json(indent=2))
        print("-" * 50)
    except KeyboardInterrupt:
        break
    except Exception as e:
        print(f"Analysis failed: {e}\n")
print("Exiting Feedback Analyzer. Goodbye!")
