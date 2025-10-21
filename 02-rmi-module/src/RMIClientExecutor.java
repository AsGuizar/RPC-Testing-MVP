import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;
import org.json.JSONObject;

/**
 * RMI Client Executor
 * Called by the Python CLI to execute RMI calls
 * Outputs results in JSON format to stdout
 */
public class RMIClientExecutor {
    
    public static void main(String[] args) {
        if (args.length < 3) {
            printError("Usage: RMIClientExecutor <host> <port> <method> [params...]");
            System.exit(1);
        }
        
        String host = args[0];
        int port;
        try {
            port = Integer.parseInt(args[1]);
        } catch (NumberFormatException e) {
            printError("Invalid port number: " + args[1]);
            System.exit(1);
            return;
        }
        
        String method = args[2];
        String[] params = new String[args.length - 3];
        System.arraycopy(args, 3, params, 0, params.length);
        
        try {
            // Locate the RMI registry
            Registry registry = LocateRegistry.getRegistry(host, port);
            
            // Lookup the remote service
            RemoteInterface service = (RemoteInterface) registry.lookup("RemoteService");
            
            // Execute the requested method
            Object result = executeMethod(service, method, params);
            
            // Output result as JSON
            printSuccess(result);
            
        } catch (Exception e) {
            printError("RMI call failed: " + e.getMessage());
            System.exit(1);
        }
    }
    
    /**
     * Execute the specified method with given parameters
     */
    private static Object executeMethod(RemoteInterface service, String method, String[] params) throws Exception {
        switch (method.toLowerCase()) {
            case "addnumbers":
                if (params.length < 2) {
                    throw new IllegalArgumentException("addNumbers requires 2 parameters");
                }
                int a = Integer.parseInt(params[0]);
                int b = Integer.parseInt(params[1]);
                return service.addNumbers(a, b);
                
            case "multiplynumbers":
                if (params.length < 2) {
                    throw new IllegalArgumentException("multiplyNumbers requires 2 parameters");
                }
                int x = Integer.parseInt(params[0]);
                int y = Integer.parseInt(params[1]);
                return service.multiplyNumbers(x, y);
                
            case "getservertime":
                return service.getServerTime();
                
            case "getgreeting":
                if (params.length < 1) {
                    throw new IllegalArgumentException("getGreeting requires 1 parameter");
                }
                return service.getGreeting(params[0]);
                
            default:
                throw new IllegalArgumentException("Unknown method: " + method);
        }
    }
    
    /**
     * Print success result as JSON
     */
    private static void printSuccess(Object result) {
        JSONObject json = new JSONObject();
        json.put("success", true);
        json.put("result", result);
        System.out.println(json.toString());
    }
    
    /**
     * Print error message as JSON
     */
    private static void printError(String message) {
        JSONObject json = new JSONObject();
        json.put("success", false);
        json.put("error", message);
        System.err.println(json.toString());
    }
}