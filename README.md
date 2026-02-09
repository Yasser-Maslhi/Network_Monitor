# Network Monitor Desktop Application

A real-time network monitoring desktop application built with Python and PyQt5 that displays comprehensive network status, traffic statistics, active connections, and bandwidth usage.

## Features

### 📊 Overview Tab
- **Real-time Bandwidth Monitoring**: Live upload and download speeds (MB/s)
- **Total Traffic Statistics**: Cumulative data sent/received since system boot
- **Connection Summary**: Quick view of active, listening, and waiting connections

### 🌐 Network Interfaces Tab
- View all network interfaces on your system
- Interface status (Up/Down)
- IP addresses, speed, and MTU information
- Real-time status updates

### 🔌 Active Connections Tab
- Live monitoring of all active network connections
- Protocol type (TCP/UDP)
- Local and remote addresses
- Connection status and process ID (PID)
- Auto-refresh every second

### 📈 Statistics Tab
- Network error tracking (incoming/outgoing)
- Packet drop statistics
- Comprehensive error monitoring

## Requirements

- Python 3.6 or higher
- PyQt5
- psutil

## Installation

### Step 1: Install Dependencies

```bash
pip install pyqt5 psutil
```

Or using pip3:

```bash
pip3 install pyqt5 psutil
```

### Step 2: Run the Application

```bash
python3 main.py
```

Or make it executable and run directly:

```bash
chmod +x main.py
./main.py
```

## Usage

Once launched, the application will automatically start monitoring your network:

1. **Overview Tab**: Check your current bandwidth usage and connection summary
2. **Network Interfaces Tab**: View all network adapters and their status
3. **Active Connections Tab**: Monitor all active network connections in real-time
4. **Statistics Tab**: Track network errors and packet drops

The application updates all information every second automatically.

## Permissions

On Linux systems, viewing all network connections may require elevated privileges. If you see limited connection information, try running with sudo:

```bash
sudo python3 main.py
```

## Platform Support

- **Linux**: Full support (tested on Ubuntu)
- **Windows**: Full support
- **macOS**: Full support

## Screenshots Description

The application features:
- Clean, modern interface with tabbed navigation
- Color-coded status indicators (green for active, red for inactive)
- Real-time updating displays
- Easy-to-read tables with sortable columns

## Technical Details

### Architecture

The application consists of two main components:

1. **network_monitor.py**: Backend module that handles all network monitoring logic
   - Uses `psutil` library for cross-platform network statistics
   - Provides methods for bandwidth calculation, interface enumeration, and connection tracking

2. **main.py**: Frontend GUI application
   - Built with PyQt5 for cross-platform desktop support
   - Uses QTimer for real-time updates (1-second intervals)
   - Organized with tabbed interface for different monitoring views

### Key Metrics Monitored

- **Bandwidth**: Upload/download speeds calculated from byte deltas
- **Traffic**: Total bytes and packets sent/received
- **Connections**: Active TCP/UDP connections with status
- **Interfaces**: Network adapter information and status
- **Errors**: Network errors and packet drops

## Troubleshooting

### Issue: "Permission denied" errors
**Solution**: Run with elevated privileges (sudo on Linux/macOS, Administrator on Windows)

### Issue: Empty connections table
**Solution**: Some systems require root/admin privileges to view all connections

### Issue: Application won't start
**Solution**: Ensure all dependencies are installed correctly:
```bash
pip3 install --upgrade pyqt5 psutil
```

## License

This application is created by Yaser Mslhi

## Contributing

Feel free to enhance the application with additional features such as:
- Bandwidth usage graphs and charts
- Export data to CSV/JSON
- Network alerts and notifications
- Historical data tracking
- Custom refresh intervals
- Dark mode theme

## Author

Created with Python, PyQt5, and psutil for comprehensive network monitoring.
# Network_Monitor
