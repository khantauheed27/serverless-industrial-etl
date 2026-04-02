import functions_framework
import pandas as pd
from google.cloud import storage
from google.cloud import pubsub_v1
import io
import os
from datetime import datetime

storage_client = storage.Client()
publisher = pubsub_v1.PublisherClient()
PROJECT_ID = "honors-industrial-etl"
TOPIC_ID = "high-temp-alerts"

@functions_framework.cloud_event
def process_industrial_data(cloud_event):
    data = cloud_event.data
    bucket_name = data["bucket"]
    file_name = data["name"]
    
    processed_bucket_name = os.environ.get('PROCESSED_BUCKET')
    topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)
    
    try:
        # 1. Download
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(file_name)
        content = blob.download_as_text()
        df = pd.read_csv(io.StringIO(content))

        # 2. Alerting Logic
        if 'temperature' in df.columns:
            max_temp = df['temperature'].max()
            if max_temp > 100:
                alert_msg = f"ALERT: High temperature {max_temp}C detected in {file_name}"
                publisher.publish(topic_path, alert_msg.encode("utf-8"))
                print(f"Published alert for {max_temp}C")

        # 3. Honors Cleaning Logic
        df.drop_duplicates(inplace=True)
        if 'temperature' in df.columns:
            df = df[(df['temperature'] <= 150)]
            df['temperature'] = df['temperature'].fillna(df['temperature'].mean())

        # 4. Save as Parquet
        output_name = f"year={datetime.now().year}/month={datetime.now().month}/{file_name.replace('.csv', '.parquet')}"
        pq_buffer = io.BytesIO()
        df.to_parquet(pq_buffer, engine='pyarrow')
        
        # 5. Upload
        target_bucket = storage_client.bucket(processed_bucket_name)
        target_blob = target_bucket.blob(output_name)
        target_blob.upload_from_string(pq_buffer.getvalue())
        
        print(f"Successfully processed: {file_name}")

    except Exception as e:
        print(f"Error: {str(e)}")