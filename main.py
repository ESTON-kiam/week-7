main():
    dataset = load_dataset(file_path)
    if dataset is not None:
        analyze_data(dataset)
        plot_line_chart(dataset)
        plot_bar_chart(dataset)
        plot_histogram(dataset)
        plot_scatter_plot(dataset)
