using System;
using System.Runtime.Remoting;
using System.Runtime.Remoting.Channels;
using System.Runtime.Remoting.Channels.Tcp;

namespace NetRemotingServer
{
    /// <summary>
    /// .NET Remoting Server Host
    /// Starts the remoting service and registers the remote object
    /// </summary>
    class ServerHost
    {
        static void Main(string[] args)
        {
            int port = 8085; // Default port

            if (args.Length > 0)
            {
                if (!int.TryParse(args[0], out port))
                {
                    Console.Error.WriteLine("Invalid port number. Using default: 8085");
                    port = 8085;
                }
            }

            try
            {
                // Create and register a TCP channel
                TcpChannel channel = new TcpChannel(port);
                ChannelServices.RegisterChannel(channel, false);

                // Register the remote object type
                RemotingConfiguration.RegisterWellKnownServiceType(
                    typeof(RemoteObject),
                    "RemoteObject",
                    WellKnownObjectMode.SingleCall
                );

                Console.WriteLine("🚀 .NET Remoting Server started on port " + port);
                Console.WriteLine("   Service URI: tcp://localhost:" + port + "/RemoteObject");
                Console.WriteLine("   Available methods:");
                Console.WriteLine("     - AddNumbers(int a, int b)");
                Console.WriteLine("     - GetMessage(string key)");
                Console.WriteLine("     - ProcessData(string input)");
                Console.WriteLine("     - GetServerTime()");
                Console.WriteLine("     - MultiplyNumbers(int a, int b)");
                Console.WriteLine("\n   Press Enter to stop the server\n");

                // Keep the server running
                Console.ReadLine();

                Console.WriteLine("\n⚠️  Shutting down .NET Remoting server...");
            }
            catch (Exception ex)
            {
                Console.Error.WriteLine("❌ .NET Remoting Server exception: " + ex.Message);
                Console.Error.WriteLine(ex.StackTrace);
            }
        }
    }
}