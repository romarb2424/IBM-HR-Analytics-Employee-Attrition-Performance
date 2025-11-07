"""Example module for data loading and simple utilities."""
import pandas as pd
import os

def load_data(path):
    """Load CSV data from the given path."""
    return pd.read_csv(path)

if __name__ == '__main__':
    print('Example src module. Replace with your project code.')
