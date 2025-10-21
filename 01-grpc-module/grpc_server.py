"""
gRPC Server Implementation
Run this server before testing gRPC calls
"""

import grpc
from concurrent import futures
import time
import sys
import os

# Add proto directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'proto'))

import testing_service_pb2
import testing_service_pb2_grpc

class TestingServiceServicer(testing_service_pb2_grpc.TestingServiceServicer):
    """Implementation of the TestingService"""
    
    def SayHello(self, request, context):
        """Simple greeting method"""
        greeting = f"Hello, {request.name}! Welcome to gRPC testing."
        print(f"[gRPC Server] SayHello called with name: {request.name}")
        return testing_service_pb2.HelloResponse(greeting=greeting)
    
    def AddNumbers(self, request, context):
        """Add two numbers"""
        result = request.a + request.b
        print(f"[gRPC Server] AddNumbers called: {request.a} + {request.b} = {result}")
        return testing_service_pb2.NumbersResponse(result=result)
    
    def GetMessage(self, request, context):
        """Get a message based on a key"""
        messages = {
            'test': 'This is a test message',
            'welcome': 'Welcome to the gRPC testing service',
            'default': 'No specific message found'
        }
        message = messages.get(request.key, messages['default'])
        timestamp = int(time.time())
        
        print(f"[gRPC Server] GetMessage called with key: {request.key}")
        return testing_service_pb2.MessageResponse(
            message=message,
            timestamp=timestamp
        )

def serve(port=50051):
    """Start the gRPC server"""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    testing_service_pb2_grpc.add_TestingServiceServicer_to_server(
        TestingServiceServicer(), server
    )
    
    server_address = f'[::]:{port}'
    server.add_insecure_port(server_address)
    server.start()
    
    print(f"🚀 gRPC Server started on port {port}")
    print(f"   Available methods:")
    print(f"     - SayHello(name)")
    print(f"     - AddNumbers(a, b)")
    print(f"     - GetMessage(key)")
    print(f"\n   Press Ctrl+C to stop the server\n")
    
    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        print("\n\n⚠️  Shutting down gRPC server...")
        server.stop(0)

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='gRPC Testing Server')
    parser.add_argument('--port', type=int, default=50051, help='Port to listen on')
    args = parser.parse_args()
    
    serve(args.port)