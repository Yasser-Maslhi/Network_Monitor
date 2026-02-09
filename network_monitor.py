import psutil
import time
from datetime import datetime
from typing import Dict, List, Tuple

class NetworkMonitor:
    """Backend class for monitoring network statistics and status"""
    
    def __init__(self):
        self.last_net_io = psutil.net_io_counters()
        self.last_time = time.time()
        
    def get_network_interfaces(self) -> Dict:
        """Get all network interfaces and their addresses"""
        interfaces = {}
        addrs = psutil.net_if_addrs()
        stats = psutil.net_if_stats()
        
        for interface_name, interface_addresses in addrs.items():
            interfaces[interface_name] = {
                'addresses': [],
                'is_up': stats[interface_name].isup if interface_name in stats else False,
                'speed': stats[interface_name].speed if interface_name in stats else 0,
                'mtu': stats[interface_name].mtu if interface_name in stats else 0
            }
            
            for addr in interface_addresses:
                addr_info = {
                    'family': str(addr.family),
                    'address': addr.address,
                    'netmask': addr.netmask,
                    'broadcast': addr.broadcast
                }
                interfaces[interface_name]['addresses'].append(addr_info)
                
        return interfaces
    
    def get_bandwidth_usage(self) -> Tuple[float, float]:
        """Get current upload and download speeds in MB/s"""
        current_net_io = psutil.net_io_counters()
        current_time = time.time()
        
        time_delta = current_time - self.last_time
        
        if time_delta > 0:
            bytes_sent = current_net_io.bytes_sent - self.last_net_io.bytes_sent
            bytes_recv = current_net_io.bytes_recv - self.last_net_io.bytes_recv
            
            upload_speed = (bytes_sent / time_delta) / (1024 * 1024)  # MB/s
            download_speed = (bytes_recv / time_delta) / (1024 * 1024)  # MB/s
        else:
            upload_speed = 0
            download_speed = 0
        
        self.last_net_io = current_net_io
        self.last_time = current_time
        
        return upload_speed, download_speed
    
    def get_total_traffic(self) -> Dict:
        """Get total network traffic statistics"""
        net_io = psutil.net_io_counters()
        
        return {
            'bytes_sent': net_io.bytes_sent / (1024 * 1024 * 1024),  # GB
            'bytes_recv': net_io.bytes_recv / (1024 * 1024 * 1024),  # GB
            'packets_sent': net_io.packets_sent,
            'packets_recv': net_io.packets_recv,
            'errin': net_io.errin,
            'errout': net_io.errout,
            'dropin': net_io.dropin,
            'dropout': net_io.dropout
        }
    
    def get_active_connections(self) -> List[Dict]:
        """Get all active network connections"""
        connections = []
        
        try:
            for conn in psutil.net_connections(kind='inet'):
                conn_info = {
                    'fd': conn.fd,
                    'family': str(conn.family),
                    'type': str(conn.type),
                    'local_addr': f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else "N/A",
                    'remote_addr': f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else "N/A",
                    'status': conn.status,
                    'pid': conn.pid
                }
                connections.append(conn_info)
        except (psutil.AccessDenied, PermissionError):
            # Some connections may require elevated privileges
            pass
            
        return connections
    
    def get_connection_stats(self) -> Dict:
        """Get connection statistics by status"""
        stats = {
            'ESTABLISHED': 0,
            'LISTEN': 0,
            'TIME_WAIT': 0,
            'CLOSE_WAIT': 0,
            'OTHER': 0
        }
        
        try:
            for conn in psutil.net_connections(kind='inet'):
                status = conn.status
                if status in stats:
                    stats[status] += 1
                else:
                    stats['OTHER'] += 1
        except (psutil.AccessDenied, PermissionError):
            pass
            
        return stats
    
    def get_internet_status(self) -> bool:
        """Check if there's an active internet connection"""
        try:
            # Check if there are any established connections
            for conn in psutil.net_connections(kind='inet'):
                if conn.status == 'ESTABLISHED' and conn.raddr:
                    return True
        except (psutil.AccessDenied, PermissionError):
            pass
        
        # Fallback: check if any interface is up
        stats = psutil.net_if_stats()
        for interface, stat in stats.items():
            if stat.isup and interface != 'lo':
                return True
                
        return False
