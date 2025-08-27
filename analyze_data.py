function analyze_data(dataset):
    compute summary statistics (.describe())
    print summary statistics
    
    group dataset by categorical column (e.g., species, region)
    compute mean of numerical columns per group
    print grouped means
    
    identify and print interesting patterns (e.g., which group has highest average)
    return analyzed results
    except FileNotFoundError:
        print "File not found!"
        return None