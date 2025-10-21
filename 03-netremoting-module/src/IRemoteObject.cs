using System;
using System.Runtime.Remoting;

namespace NetRemotingContracts
{
    // La interfaz DEBE heredar de MarshalByRefObject o de una clase que herede de ella.
    // Aquí usamos una clase base abstracta simple.

    public abstract class IRemoteObject : MarshalByRefObject
    {
        // NO HAY IMPLEMENTACIÓN, solo la definición (firma) de los métodos.
        public abstract int AddNumbers(int a, int b);
        public abstract string GetMessage(string key);
        public abstract string ProcessData(string input);
        public abstract long GetServerTime();
        public abstract int MultiplyNumbers(int a, int b);
    }
}