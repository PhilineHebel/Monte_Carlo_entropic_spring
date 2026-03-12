def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--NeuralNetwork", choices=["1", "2", "both"], default="1")
    args = parser.parse_args()

    if args.NeuralNetwork in ["1", "both"]:
        MLP_model = run_MLP1()
        performance = run_test_performance(MLP_model)
        apply_nn(MLP_model, performance)

    if args.NeuralNetwork in ["2", "both"]:
        MLP_model = run_MLP2()
        performance = run_test_performance(MLP_model)
        apply_nn(MLP_model, performance)

if __name__ == "__main__":
    main()