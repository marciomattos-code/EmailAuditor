import pandas as pd
class CSVReport:
    @staticmethod
    def save(path,data):
        pd.DataFrame(data).to_csv(path,index=False)
