"""Manual sandbox PySpark starter; no import side effects, no model deployment."""
def run(spark, authorization):
    if authorization != "APPROVED_SYNTHETIC_SANDBOX":
        raise ValueError("explicit authorization required")
    df=spark.createDataFrame([("M1",1.0,0),("M2",2.0,0),("M1",5.0,1),("M2",6.0,1)],"asset string, vibration double, label int")
    # Show training summaries only; full point-in-time validation uses the offline fixture.
    return df.groupBy("label").avg("vibration").orderBy("label").collect()
