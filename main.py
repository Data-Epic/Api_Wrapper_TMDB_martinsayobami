from tmdb.pipeline import Pipeline

if __name__ == "__main__":
    pipeline = Pipeline()
    pipeline.run()
    print("Report saved to movies_report.json")