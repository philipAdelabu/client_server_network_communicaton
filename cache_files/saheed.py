#!/usr/bin/env python
# coding: utf-8

# In[ ]:


from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType

# Initialize Spark session
spark = SparkSession.builder.appName("CyberDefenseExercise").getOrCreate()

# Define the schema for IPFIX entries
ipfix_schema = StructType.fromJson(spark.read.text("cz.muni.csirt.IpfixEntry/schema.jsch").first()['value'])

# Define the schema for Syslog entries
syslog_schema = StructType.fromJson(spark.read.text("cz.muni.csirt.SyslogEntry/schema.jsch").first()['value'])

# Define the schema for Winlog entries
winlog_schema = StructType.fromJson(spark.read.text("cz.muni.csirt.WinlogEntry/schema.jsch").first()['value'])

# Read IPFIX data
ipfix_data = spark.read.schema(ipfix_schema).json("cz.muni.csirt.IpfixEntry/data.json.gz")

# Read Syslog data
syslog_data = spark.read.schema(syslog_schema).json("cz.muni.csirt.SyslogEntry/data.json.gz")

# Read Winlog data
winlog_data = spark.read.schema(winlog_schema).json("cz.muni.csirt.WinlogEntry/data.json.gz")

# Combine all data into a single DataFrame
all_data = ipfix_data.union(syslog_data).union(winlog_data)

# Define Kafka configurations
kafka_bootstrap_servers = "your_kafka_bootstrap_servers"
kafka_topic = "your_kafka_topic"

# Write data to Kafka
kafka_stream_query = all_data \
    .selectExpr("CAST(timestamp AS STRING) AS key", "to_json(struct(*)) AS value") \
    .writeStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", kafka_bootstrap_servers) \
    .option("topic", kafka_topic) \
    .option("checkpointLocation", "/your/checkpoint/directory") \
    .start()

# Monitor latency and other metrics
kafka_stream_query.awaitTermination()

