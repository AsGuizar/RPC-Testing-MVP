#!/usr/bin/env python3
"""
RPC Testing CLI - Main Entry Point
A unified testing tool for gRPC, RMI, and .NET Remoting protocols
"""

import argparse
import sys
import json
from pathlib import Path
from client_wrapper import ClientWrapper
from util.output_formatter import OutputFormatter

def parse_params(params_str):
    """Parse comma-separated parameters into a list"""
    if not params_str:
        return []
    return [p.strip() for p in params_str.split(',')]

def main():
    parser = argparse.ArgumentParser(
        description='RPC Testing Tool - Test gRPC, RMI, and .NET Remoting services',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --protocol grpc --method SayHello --params "World"
  %(prog)s --protocol rmi --method AddNumbers --params "5,10"
  %(prog)s --protocol net-remoting --method GetMessage --params "test"
  %(prog)s --list-services --protocol grpc
        """
    )
    
    parser.add_argument(
        '--protocol', '-p',
        choices=['grpc', 'rmi', 'net-remoting'],
        required=True,
        help='The RPC protocol to use'
    )
    
    parser.add_argument(
        '--method', '-m',
        help='The remote method to call'
    )
    
    parser.add_argument(
        '--params',
        help='Comma-separated parameters for the method (e.g., "5,10" or "Hello,World")'
    )
    
    parser.add_argument(
        '--host',
        default='localhost',
        help='Server host (default: localhost)'
    )
    
    parser.add_argument(
        '--port',
        type=int,
        help='Server port (uses default from config if not specified)'
    )
    
    parser.add_argument(
        '--list-services', '-l',
        action='store_true',
        help='List available services and methods for the protocol'
    )
    
    parser.add_argument(
        '--json-output', '-j',
        action='store_true',
        help='Output results in JSON format'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose output'
    )
    
    args = parser.parse_args()
    
    # Initialize the client wrapper
    wrapper = ClientWrapper(verbose=args.verbose)
    
    try:
        # Handle list services command
        if args.list_services:
            services = wrapper.list_services(args.protocol)
            if args.json_output:
                print(json.dumps(services, indent=2))
            else:
                OutputFormatter.print_services(args.protocol, services)
            return 0
        
        # Validate required arguments for method calls
        if not args.method:
            parser.error("--method is required when not using --list-services")
        
        # Parse parameters
        params = parse_params(args.params)
        
        # Execute the RPC call
        print(f"\n🚀 Calling {args.protocol.upper()} method: {args.method}")
        if params:
            print(f"   Parameters: {params}")
        print(f"   Target: {args.host}:{args.port or 'default'}\n")
        
        result = wrapper.execute(
            protocol=args.protocol,
            method=args.method,
            params=params,
            host=args.host,
            port=args.port
        )
        
        # Display results
        if args.json_output:
            print(json.dumps(result, indent=2))
        else:
            OutputFormatter.print_result(result)
        
        return 0 if result.get('success') else 1
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user")
        return 130
    except Exception as e:
        if args.verbose:
            import traceback
            traceback.print_exc()
        else:
            print(f"\n❌ Error: {str(e)}", file=sys.stderr)
        return 1

if __name__ == '__main__':
    sys.exit(main())