import java.rmi.RemoteException;
import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;
import java.rmi.server.UnicastRemoteObject;

/**
 * RMI Server Implementation
 * Implements the remote interface and provides the actual service logic
 */
public class RemoteImpl extends UnicastRemoteObject implements RemoteInterface {
    
    public RemoteImpl() throws RemoteException {
        super();
    }
    
    @Override
    public int addNumbers(int a, int b) throws RemoteException {
        System.out.println("[RMI Server] addNumbers called: " + a + " + " + b);
        return a + b;
    }
    
    @Override
    public int multiplyNumbers(int a, int b) throws RemoteException {
        System.out.println("[RMI Server] multiplyNumbers called: " + a + " * " + b);
        return a * b;
    }
    
    @Override
    public long getServerTime() throws RemoteException {
        System.out.println("[RMI Server] getServerTime called");
        return System.currentTimeMillis();
    }
    
    @Override
    public String getGreeting(String name) throws RemoteException {
        System.out.println("[RMI Server] getGreeting called for: " + name);
        return "Hello, " + name + "! Welcome to RMI testing.";
    }
    
    /**
     * Start the RMI server
     */
    public static void main(String[] args) {
        int port = 1099; // Default RMI registry port
        
        if (args.length > 0) {
            try {
                port = Integer.parseInt(args[0]);
            } catch (NumberFormatException e) {
                System.err.println("Invalid port number. Using default: 1099");
            }
        }
        
        try {
            // Create and export the remote object
            RemoteImpl server = new RemoteImpl();
            
            // Create or get the RMI registry
            Registry registry = LocateRegistry.createRegistry(port);
            
            // Bind the remote object to the registry
            registry.rebind("RemoteService", server);
            
            System.out.println("🚀 RMI Server started on port " + port);
            System.out.println("   Service name: RemoteService");
            System.out.println("   Available methods:");
            System.out.println("     - addNumbers(int a, int b)");
            System.out.println("     - multiplyNumbers(int a, int b)");
            System.out.println("     - getServerTime()");
            System.out.println("     - getGreeting(String name)");
            System.out.println("\n   Press Ctrl+C to stop the server\n");
            
            // Keep the server running
            Thread.currentThread().join();
            
        } catch (Exception e) {
            System.err.println("❌ RMI Server exception: " + e.getMessage());
            e.printStackTrace();
        }
    }
}