import java.rmi.Remote;
import java.rmi.RemoteException;

/**
 * Remote Interface for RMI Testing Service
 * Defines the methods that can be called remotely
 */
public interface RemoteInterface extends Remote {
    
    /**
     * Add two numbers
     * @param a First number
     * @param b Second number
     * @return Sum of a and b
     */
    int addNumbers(int a, int b) throws RemoteException;
    
    /**
     * Multiply two numbers
     * @param a First number
     * @param b Second number
     * @return Product of a and b
     */
    int multiplyNumbers(int a, int b) throws RemoteException;
    
    /**
     * Get the server's current timestamp
     * @return Server timestamp in milliseconds
     */
    long getServerTime() throws RemoteException;
    
    /**
     * Get a greeting message
     * @param name Name to greet
     * @return Greeting message
     */
    String getGreeting(String name) throws RemoteException;
}