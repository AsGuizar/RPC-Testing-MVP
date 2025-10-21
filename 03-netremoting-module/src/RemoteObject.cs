using System;
using NetRemotingContracts; // Importar el nuevo namespace

namespace NetRemotingServer
{
    /// <summary>
    /// Remote Object for .NET Remoting Testing Service
    /// This class must inherit from IRemoteObject to implement the contract.
    /// </summary>
    public class RemoteObject : IRemoteObject
    {
        public RemoteObject()
        {
            Console.WriteLine("[.NET Remoting] RemoteObject instance created");
        }

        /// <summary>
        /// Add two numbers
        /// </summary>
        public override int AddNumbers(int a, int b)
        {
            // Fix de sintaxis: $"" cambiado a string.Format()
            Console.WriteLine(string.Format("[.NET Remoting Server] AddNumbers called: {0} + {1}", a, b));
            return a + b;
        }

        /// <summary>
        /// Get a message based on a key
        /// </summary>
        public override string GetMessage(string key) 
        {
            // Fix de sintaxis: $"" cambiado a concatenación y comprobación de nulos
            Console.WriteLine("[.NET Remoting Server] GetMessage called with key: " + key);
            
            string lowerKey = (key != null) ? key.ToLower() : null;

            if (lowerKey == "test")
            {
                return "This is a test message from .NET Remoting";
            }
            else if (lowerKey == "welcome")
            {
                return "Welcome to .NET Remoting testing service";
            }
            else
            {
                return "Default message - no specific message found";
            }
        }

        /// <summary>
        /// Process some data and return a result
        /// </summary>
        public override string ProcessData(string input) 
        {
            // Fix de sintaxis: $"" cambiado a concatenación
            Console.WriteLine("[.NET Remoting Server] ProcessData called with: " + input);
            
            if (string.IsNullOrEmpty(input))
            {
                return "No data provided";
            }

            // Simple processing: reverse and uppercase
            char[] charArray = input.ToCharArray();
            Array.Reverse(charArray);
            return new string(charArray).ToUpper();
        }

        /// <summary>
        /// Get server timestamp
        /// </summary>
        public override long GetServerTime() 
        {
            Console.WriteLine("[.NET Remoting Server] GetServerTime called");
            return DateTimeOffset.UtcNow.ToUnixTimeMilliseconds();
        }

        /// <summary>
        /// Multiply two numbers
        /// </summary>
        public override int MultiplyNumbers(int a, int b) 
        {
            // Fix de sintaxis: $"" cambiado a string.Format()
            Console.WriteLine(string.Format("[.NET Remoting Server] MultiplyNumbers called: {0} * {1}", a, b));
            return a * b;
        }
    }
}