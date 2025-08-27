function load_dataset(file_path):
    try:
        dataset = read_csv(file_path)   # load dataset with pandas
        display first 5 rows
        check dataset info (data types)
        check for missing values
        if missing values exist:
            fill or drop them
        return cleaned dataset
    except FileNotFoundError:
        print "File not found!"
        return None
