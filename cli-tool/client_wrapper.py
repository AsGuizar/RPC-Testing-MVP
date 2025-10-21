"""
Client Wrapper - Routes requests to protocol-specific execution modules
"""

import configparser
import subprocess
import json
import sys
from pathlib import Path

class ClientWrapper:
    def __init__(self, config_path='config.ini', verbose=False):
        self.verbose = verbose
        self.config = self._load_config(config_path)
        self.base_path = Path(__file__).parent.parent
        
    def _load_config(self, config_path):
        """Load configuration from config.ini"""
        config = configparser.ConfigParser()
        config.read(config_path)
        return config
    
    def _get_default_port(self, protocol):
        """Get default port for a protocol from config"""
        port_key = f'{protocol}_port'
        if self.config.has_option('ports', port_key):
            return int(self.config.get('ports', port_key))
        # Fallback defaults
        defaults = {
            'grpc': 50051,
            'rmi': 1099,
            'net-remoting': 8085
        }
        return defaults.get(protocol)
    
    def execute(self, protocol, method, params=None, host='localhost', port=None):
        """
        Execute an RPC call through the appropriate protocol handler
        
        Args:
            protocol: 'grpc', 'rmi', or 'net-remoting'
            method: Name of the remote method to call
            params: List of parameters
            host: Server hostname
            port: Server port (uses default if None)
            
        Returns:
            Dict with keys: success, result, error, duration_ms
        """
        if params is None:
            params = []
        
        if port is None:
            port = self._get_default_port(protocol)
        
        if self.verbose:
            print(f"[DEBUG] Protocol: {protocol}, Method: {method}, Params: {params}")
        
        # Route to appropriate handler
        if protocol == 'grpc':
            return self._execute_grpc(method, params, host, port)
        elif protocol == 'rmi':
            return self._execute_rmi(method, params, host, port)
        elif protocol == 'net-remoting':
            return self._execute_netremoting(method, params, host, port)
        else:
            raise ValueError(f"Unsupported protocol: {protocol}")
    
    def _execute_grpc(self, method, params, host, port):
        """Execute gRPC call using Python gRPC client"""
        try:
            import time
            sys.path.insert(0, str(self.base_path / '01-grpc-module'))
            from grpc_client_exec import execute_grpc_call
            
            start_time = time.time()
            result = execute_grpc_call(method, params, host, port)
            duration_ms = (time.time() - start_time) * 1000
            
            return {
                'success': True,
                'result': result,
                'protocol': 'grpc',
                'duration_ms': round(duration_ms, 2)
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'protocol': 'grpc'
            }
    
    def _execute_rmi(self, method, params, host, port):
        """Execute RMI call via Java client wrapper"""
        try:
            rmi_module = self.base_path / '02-rmi-module'
            
            # Construct the CORRECT classpath using SEMICOLON for Windows compatibility
            rmi_classpath = f"{rmi_module / 'build'};{rmi_module / 'lib' / 'json.jar'}"
            
            # Build command to execute Java client
            cmd = [
                'java',
                '-cp', rmi_classpath,  # <-- CORRECTED LINE
                'RMIClientExecutor',
                host,
                str(port),
                method,
                *[str(p) for p in params]
            ]
            
            if self.verbose:
                print(f"[DEBUG] Executing: {' '.join(cmd)}")
            
            import time
            start_time = time.time()
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            duration_ms = (time.time() - start_time) * 1000
            
            if result.returncode == 0:
                # Parse JSON output from Java client
                output = json.loads(result.stdout)
                return {
                    'success': True,
                    'result': output.get('result'),
                    'protocol': 'rmi',
                    'duration_ms': round(duration_ms, 2)
                }
            else:
                return {
                    'success': False,
                    'error': result.stderr or result.stdout,
                    'protocol': 'rmi'
                }
                
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'error': 'Request timeout (30s)',
                'protocol': 'rmi'
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'protocol': 'rmi'
            }
    
    def _execute_netremoting(self, method, params, host, port):
        """Execute .NET Remoting call via C# client wrapper"""
        try:
            net_module = self.base_path / '03-netremoting-module'
            client_exe = net_module / 'bin' / 'NetRemotingClient.exe'
            
            # Build command to execute C# client
            cmd = [
                str(client_exe) if sys.platform == 'win32' else 'mono',
                str(client_exe) if sys.platform != 'win32' else None,
                host,
                str(port),
                method,
                *[str(p) for p in params]
            ]
            cmd = [c for c in cmd if c is not None]
            
            if self.verbose:
                print(f"[DEBUG] Executing: {' '.join(cmd)}")
            
            import time
            start_time = time.time()
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            duration_ms = (time.time() - start_time) * 1000
            
            if result.returncode == 0:
                # Parse JSON output from C# client
                output = json.loads(result.stdout)
                return {
                    'success': True,
                    'result': output.get('result'),
                    'protocol': 'net-remoting',
                    'duration_ms': round(duration_ms, 2)
                }
            else:
                return {
                    'success': False,
                    'error': result.stderr or result.stdout,
                    'protocol': 'net-remoting'
                }
                
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'error': 'Request timeout (30s)',
                'protocol': 'net-remoting'
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'protocol': 'net-remoting'
            }
    
    def list_services(self, protocol):
        """List available services and methods for a protocol"""
        # This would ideally introspect the actual services
        # For MVP, return hardcoded service definitions
        services = {
            'grpc': {
                'TestingService': {
                    'methods': ['SayHello', 'AddNumbers', 'GetMessage'],
                    'description': 'gRPC testing service with sample methods'
                }
            },
            'rmi': {
                'RemoteService': {
                    'methods': ['AddNumbers', 'MultiplyNumbers', 'GetServerTime'],
                    'description': 'Java RMI testing service'
                }
            },
            'net-remoting': {
                'RemoteObject': {
                    'methods': ['AddNumbers', 'GetMessage', 'ProcessData'],
                    'description': '.NET Remoting testing service'
                }
            }
        }
        return services.get(protocol, {})