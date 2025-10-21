using System;
using System.Runtime.Remoting;
using System.Runtime.Remoting.Channels;
using System.Runtime.Remoting.Channels.Tcp;
using Newtonsoft.Json;
using NetRemotingContracts; // Nuevo: Importa el contrato compartido

namespace NetRemotingClient
{
    /// <summary>
    /// .NET Remoting Client Executor
    /// Called by the Python CLI to execute .NET Remoting calls
    /// Outputs results in JSON format to stdout
    /// </summary>
    class Program
    {
        static int Main(string[] args)
        {
            if (args.Length < 3)
            {
                PrintError("Usage: NetRemotingClient <host> <port> <method> [params...]");
                return 1;
            }

            string host = args[0];
            int port;
            
            if (!int.TryParse(args[1], out port))
            {
                PrintError("Invalid port number: " + args[1]);
                return 1;
            }

            string method = args[2];
            string[] parameters = new string[args.Length - 3];
            Array.Copy(args, 3, parameters, 0, parameters.Length);

            try
            {
                // Register TCP channel for client
                TcpChannel channel = new TcpChannel();
                ChannelServices.RegisterChannel(channel, false);

                // Construct the URI
                string uri = string.Format("tcp://{0}:{1}/RemoteObject", host, port);

                // Get remote object - AHORA USA EL TIPO IRemoteObject (el contrato)
                IRemoteObject remoteObject = (IRemoteObject)Activator.GetObject(
                    typeof(IRemoteObject), // Debe usar el tipo de contrato, no la implementación
                    uri
                );

                // Execute the requested method
                object result = ExecuteMethod(remoteObject, method, parameters);

                // Output result as JSON
                PrintSuccess(result);

                return 0;
            }
            catch (Exception ex)
            {
                // Usar string.Format en lugar de $"" si hay cadenas interpoladas.
                PrintError(".NET Remoting call failed: " + ex.Message);
                return 1;
            }
        }

        /// <summary>
        /// Execute the specified method with given parameters
        /// </summary>
        // AHORA el servicio es de tipo IRemoteObject (el contrato)
        static object ExecuteMethod(IRemoteObject service, string method, string[] parameters)
        {
            switch (method.ToLower())
            {
                case "addnumbers":
                    if (parameters.Length < 2)
                        throw new ArgumentException("AddNumbers requires 2 parameters");
                    int a = int.Parse(parameters[0]);
                    int b = int.Parse(parameters[1]);
                    return service.AddNumbers(a, b);

                case "getmessage":
                    if (parameters.Length < 1)
                        throw new ArgumentException("GetMessage requires 1 parameter");
                    return service.GetMessage(parameters[0]);

                case "processdata":
                    if (parameters.Length < 1)
                        throw new ArgumentException("ProcessData requires 1 parameter");
                    return service.ProcessData(parameters[0]);

                case "getservertime":
                    return service.GetServerTime();

                case "multiplynumbers":
                    if (parameters.Length < 2)
                        throw new ArgumentException("MultiplyNumbers requires 2 parameters");
                    int x = int.Parse(parameters[0]);
                    int y = int.Parse(parameters[1]);
                    return service.MultiplyNumbers(x, y);

                default:
                    throw new ArgumentException("Unknown method: " + method);
            }
        }

        /// <summary>
        /// Print success result as JSON
        /// </summary>
        static void PrintSuccess(object result)
        {
            var json = new
            {
                success = true,
                result = result
            };
            Console.WriteLine(JsonConvert.SerializeObject(json));
        }

        /// <summary>
        /// Print error message as JSON
        /// </summary>
        static void PrintError(string message)
        {
            var json = new
            {
                success = false,
                error = message
            };
            Console.Error.WriteLine(JsonConvert.SerializeObject(json));
        }
    }
    // IMPORTANTE: Se elimina la clase RemoteObject "dummy" que estaba aquí.
}