import json
from google.protobuf.json_format import MessageToJson
from chapter_1 import hello_pb2

# JSON size
json_data = json.dumps({"name": "Numan"})
print("JSON size:", len(json_data))

# Protobuf size
msg = hello_pb2.HelloRequest(name="Numan")
print("Protobuf size:", len(msg.SerializeToString()))
