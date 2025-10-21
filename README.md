# RPC Testing MVP - Multi-Protocol Testing Tool

A unified CLI tool for testing gRPC, Java RMI, and .NET Remoting services, acting as a "Postman for RPC protocols".

## 🎯 Overview

This project demonstrates a single command-line interface capable of initiating and testing remote procedure calls across three distinct RPC technologies.

## Architecture

The system is modular, using a Python-based CLI as a router to invoke the native client executables for each protocol.

```
┌─────────────────────────────────────────┐
│     Python CLI (Unified Interface)     │
├─────────────────────────────────────────┤
│         Client Wrapper Router           │
├──────────┬───────────┬──────────────────┤
│  gRPC    │    RMI    │  .NET Remoting   │
│ (Python) │  (Java)   │     (C#)         │
└──────────┴───────────┴──────────────────┘
```

## 📋 Prerequisites

### Required Runtimes

- **Python 3.7+**: For CLI and gRPC client/server execution
- **Java JDK 8+**: For RMI compilation and execution
- **.NET Framework 4.8** or compatible runtime (e.g., Mono): For .NET Remoting execution

### Protocol Dependencies

| Protocol      | Component          | Dependency               | Notes                                          |
| ------------- | ------------------ | ------------------------ | ---------------------------------------------- |
| gRPC          | Python CLI         | `grpcio`, `grpcio-tools` | Install via `pip3 install grpcio grpcio-tools` |
| RMI           | Java Client/Server | `json.jar`               | Handled by the build script                    |
| .NET Remoting | C# Client          | `Newtonsoft.Json.dll`    | Required for standardized JSON output          |

## 🚀 Quick Start Guide

### 1. Build All Components

Execute the unified build script from the root directory:

```bash
chmod +x build.sh
./build.sh
```

This script handles proto generation, RMI compilation, and .NET Remoting compilation (assuming `csc.exe` is available in your PATH, e.g., via Developer PowerShell).

### 2. Start the Servers

You must start each server in a separate terminal window before testing.

| Protocol      | Directory                   | Command                                  | Default Port |
| ------------- | --------------------------- | ---------------------------------------- | ------------ |
| gRPC          | `01-grpc-module`            | `python3 grpc_server.py`                 | 50051        |
| RMI           | `02-rmi-module`             | `java -cp build:lib/json.jar RemoteImpl` | 1099         |
| .NET Remoting | `03-netremoting-module/src` | `.\ServerHost.exe`                       | 8085         |

### 3. Test with the Unified CLI

Execute these commands from the `cli-tool` directory:

| Protocol      | Method     | Command Example                                                                |
| ------------- | ---------- | ------------------------------------------------------------------------------ |
| gRPC          | SayHello   | `python3 main.py --protocol grpc --method SayHello --params "World"`           |
| RMI           | AddNumbers | `python3 main.py --protocol rmi --method AddNumbers --params "5,10"`           |
| .NET Remoting | AddNumbers | `python3 main.py --protocol net-remoting --method AddNumbers --params "55,12"` |

## 📖 Usage Examples

### CLI Commands

```bash
# Call a method (The most common command)
python3 main.py --protocol <protocol> --method <method> --params <param1,param2...>

# List available services
python3 main.py --protocol grpc --list-services

# Get verbose output for debugging
python3 main.py --protocol net-remoting --method GetMessage --params "test" --verbose

# Force JSON output for integration
python3 main.py --protocol rmi --method GetServerTime --json-output
```

### Protocol-Specific Methods

| Service       | Method          | Parameters | Description                                   |
| ------------- | --------------- | ---------- | --------------------------------------------- |
| gRPC          | SayHello        | string     | Returns a simple greeting                     |
| gRPC          | AddNumbers      | int, int   | Adds two integers                             |
| RMI           | MultiplyNumbers | int, int   | Multiplies two integers                       |
| RMI           | GetServerTime   | (none)     | Returns the server's timestamp                |
| .NET Remoting | ProcessData     | string     | Reverses and uppercases the input string      |
| .NET Remoting | GetMessage      | string     | Returns a predefined message based on the key |

## 🛠️ .NET Remoting Module: Compilation & Troubleshooting

The compilation of the `03-netremoting-module` is the most complex due to its reliance on the old C# compiler (`csc`) and the need to manually manage references and the contract definition (`IRemoteObject`).

### Successful Compilation Steps

Executed from `03-netremoting-module\src`:

All three components must be compiled in order using `csc.exe` (found in the Developer Command Prompt/PowerShell).

#### 1. Compile the Contract (DLL)

Creates `IRemoteObject.dll`, which defines the methods.

```bash
csc /t:library /r:System.Runtime.Remoting.dll IRemoteObject.cs
```

#### 2. Compile the Server (EXE)

Creates `ServerHost.exe` (and `RemoteObject.dll` if not in the same command). Links against the contract DLL.

```bash
csc /t:exe /r:System.Runtime.Remoting.dll,IRemoteObject.dll RemoteObject.cs ServerHost.cs
```

#### 3. Compile the Client (EXE)

Creates `NetRemotingClient.exe`. Links against the contract DLL and the JSON library.

```bash
csc /t:exe /r:System.Runtime.Remoting.dll,IRemoteObject.dll,Newtonsoft.Json.dll NetRemotingClient.cs
```

### Confirmed Test Cases

These tests were executed successfully after resolving all compilation errors, verifying the RPC functionality:

| Method          | Command Line Input                                           | Server Output (Console)                        | Client Output (JSON)                   |
| --------------- | ------------------------------------------------------------ | ---------------------------------------------- | -------------------------------------- |
| AddNumbers      | `.\NetRemotingClient.exe localhost 8085 AddNumbers 55 12`    | `[...Server] AddNumbers called: 55 + 12`       | `{"success":true,"result":67}`         |
| ProcessData     | `.\NetRemotingClient.exe localhost 8085 ProcessData SUCCESS` | `[...Server] ProcessData called with: SUCCESS` | `{"success":true,"result":"SSESCCUS"}` |
| MultiplyNumbers | `.\NetRemotingClient.exe localhost 8085 MultiplyNumbers 7 6` | `[...Server] MultiplyNumbers called: 7 * 6`    | `{"success":true,"result":42}`         |

## 📁 Project Structure

```
/rpc-testing-mvp
├── cli-tool/
│   ├── main.py                      # Main CLI entry point
│   ├── client_wrapper.py            # Protocol router
│   └── ...
├── 01-grpc-module/
│   ├── proto/                       # .proto definition
│   ├── grpc_server.py               # Server implementation
│   └── ...
├── 02-rmi-module/
│   ├── src/                         # Java source files
│   └── build/                       # Compiled Java classes
│
├── 03-netremoting-module/
│   ├── src/
│   │   ├── IRemoteObject.cs         # RPC Contract (Abstract Base)
│   │   ├── RemoteObject.cs          # Server Implementation (Uses 'override')
│   │   ├── ServerHost.cs            # Server entry point
│   │   └── NetRemotingClient.cs     # Client executable
│   └── ...
└── build.sh                         # Build script
```

## 🔧 Configuration

The configuration file `cli-tool/config.ini` dictates the host and port for each service:

```ini
[ports]
grpc_port = 50051
rmi_port = 1099
net-remoting_port = 8085

[timeouts]
default_timeout = 30
```

## 📝 License

MIT License
