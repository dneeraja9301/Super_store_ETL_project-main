def transform_data(data):
    """
    Transforms the extracted data to include derived metrics.
    """
    try:
        # Add derived columns
        data['Profit Margin'] = data['Profit'] / data['Sales']
        data['Total Sales'] = data.groupby(['Region', 'Category'])['Sales'].transform('sum')
        data['Total Profit'] = data.groupby(['Region', 'Category'])['Profit'].transform('sum')

        print("Data transformation successful.")
        return data
    except Exception as e:
        print(f"Error in data transformation: {e}")
        return None
