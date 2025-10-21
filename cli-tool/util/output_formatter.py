"""
Output Formatter - Standardize and beautify CLI output
"""

class OutputFormatter:
    
    # Color codes for terminal output
    COLORS = {
        'green': '\033[92m',
        'red': '\033[91m',
        'blue': '\033[94m',
        'yellow': '\033[93m',
        'cyan': '\033[96m',
        'bold': '\033[1m',
        'end': '\033[0m'
    }
    
    @classmethod
    def _color(cls, text, color):
        """Apply color to text"""
        return f"{cls.COLORS.get(color, '')}{text}{cls.COLORS['end']}"
    
    @classmethod
    def print_result(cls, result):
        """Print the result of an RPC call in a formatted way"""
        print("\n" + "="*60)
        
        if result.get('success'):
            print(cls._color("✓ SUCCESS", 'green') + cls._color(" - Call completed successfully", 'bold'))
            print("="*60)
            
            print(f"\n{cls._color('Protocol:', 'cyan')} {result.get('protocol', 'unknown').upper()}")
            
            if 'duration_ms' in result:
                duration = result['duration_ms']
                duration_color = 'green' if duration < 100 else 'yellow' if duration < 1000 else 'red'
                print(f"{cls._color('Duration:', 'cyan')} {cls._color(f'{duration}ms', duration_color)}")
            
            print(f"\n{cls._color('Result:', 'cyan')}")
            print(cls._color(f"  {result.get('result')}", 'bold'))
            
        else:
            print(cls._color("✗ FAILED", 'red') + cls._color(" - Call failed", 'bold'))
            print("="*60)
            
            print(f"\n{cls._color('Protocol:', 'cyan')} {result.get('protocol', 'unknown').upper()}")
            print(f"\n{cls._color('Error:', 'red')}")
            print(f"  {result.get('error', 'Unknown error')}")
        
        print("\n" + "="*60 + "\n")
    
    @classmethod
    def print_services(cls, protocol, services):
        """Print available services for a protocol"""
        print("\n" + "="*60)
        print(cls._color(f"{protocol.upper()} - Available Services", 'bold'))
        print("="*60 + "\n")
        
        if not services:
            print(cls._color("No services found", 'yellow'))
            return
        
        for service_name, service_info in services.items():
            print(cls._color(f"📦 {service_name}", 'blue'))
            if service_info.get('description'):
                print(f"   {service_info['description']}")
            
            print(f"\n   {cls._color('Methods:', 'cyan')}")
            for method in service_info.get('methods', []):
                print(f"     • {method}")
            print()
        
        print("="*60 + "\n")