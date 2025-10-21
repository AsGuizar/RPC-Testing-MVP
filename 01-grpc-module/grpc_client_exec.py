"""
gRPC Client Executor
Called by the CLI wrapper to execute gRPC calls
"""

import grpc
import sys
import os

# Add proto directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'proto'))

import testing_service_pb2
import testing_service_pb2_grpc

def execute_grpc_call(method, params, host='localhost', port=50051):
    """
    Execute a gRPC call
    
    Args:
        method: Name of the method to call
        params: List of parameters
        host: Server hostname
        port: Server port
        
    Returns:
        The result of the call
    """
    # Create channel
    channel = grpc.insecure_channel(f'{host}:{port}')
    stub = testing_service_pb2_grpc.TestingServiceStub(channel)
    
    try:
        if method == 'SayHello':
            if len(params) < 1:
                raise ValueError("SayHello requires 1 parameter: name")
            request = testing_service_pb2.HelloRequest(name=params[0])
            response = stub.SayHello(request)
            return response.greeting
        
        elif method == 'AddNumbers':
            if len(params) < 2:
                raise ValueError("AddNumbers requires 2 parameters: a, b")
            a = int(params[0])
            b = int(params[1])
            request = testing_service_pb2.NumbersRequest(a=a, b=b)
            response = stub.AddNumbers(request)
            return response.result
        
        elif method == 'GetMessage':
            if len(params) < 1:
                raise ValueError("GetMessage requires 1 parameter: key")
            request = testing_service_pb2.MessageRequest(key=params[0])
            response = stub.GetMessage(request)
            return f"{response.message} (timestamp: {response.timestamp})"
        
        else:
            raise ValueError(f"Unknown method: {method}")
            
    finally:
        channel.close()

if __name__ == '__main__':
    # Allow direct execution for testing
    if len(sys.argv) < 3:
        print("Usage: python grpc_client_exec.py <method> <param1> [param2] ...")
        sys.exit(1)
    
    method = sys.argv[1]
    params = sys.argv[2:]
    
    try:
        result = execute_grpc_call(method, params)
        print(result)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)