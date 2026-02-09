#!/usr/bin/env python3
import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QTableWidget, QTableWidgetItem,
                             QTabWidget, QGroupBox, QGridLayout, QHeaderView)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont, QColor
from network_monitor import NetworkMonitor
from datetime import datetime

class NetworkMonitorApp(QMainWindow):
    """Main GUI application for network monitoring"""
    
    def __init__(self):
        super().__init__()
        self.monitor = NetworkMonitor()
        self.upload_history = []
        self.download_history = []
        self.max_history = 60  # Keep last 60 data points
        
        self.init_ui()
        
        # Setup timer for real-time updates
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_data)
        self.timer.start(1000)  # Update every second
        
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle('Network Monitor - Real-time Network Status')
        self.setGeometry(100, 100, 1200, 800)
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Title
        title = QLabel('Network Monitor')
        title.setFont(QFont('Arial', 20, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)
        
        # Status indicator
        self.status_label = QLabel('Status: Checking...')
        self.status_label.setFont(QFont('Arial', 12))
        self.status_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.status_label)
        
        # Create tab widget
        tabs = QTabWidget()
        main_layout.addWidget(tabs)
        
        # Tab 1: Overview
        overview_tab = self.create_overview_tab()
        tabs.addTab(overview_tab, 'Overview')
        
        # Tab 2: Interfaces
        interfaces_tab = self.create_interfaces_tab()
        tabs.addTab(interfaces_tab, 'Network Interfaces')
        
        # Tab 3: Connections
        connections_tab = self.create_connections_tab()
        tabs.addTab(connections_tab, 'Active Connections')
        
        # Tab 4: Statistics
        stats_tab = self.create_stats_tab()
        tabs.addTab(stats_tab, 'Statistics')
        
        # Footer with last update time
        self.footer_label = QLabel('Last updated: Never')
        self.footer_label.setAlignment(Qt.AlignCenter)
        self.footer_label.setFont(QFont('Arial', 9))
        main_layout.addWidget(self.footer_label)
        
    def create_overview_tab(self):
        """Create overview tab with bandwidth and quick stats"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Bandwidth group
        bandwidth_group = QGroupBox('Real-time Bandwidth Usage')
        bandwidth_layout = QGridLayout()
        
        # Upload speed
        bandwidth_layout.addWidget(QLabel('Upload Speed:'), 0, 0)
        self.upload_label = QLabel('0.00 MB/s')
        self.upload_label.setFont(QFont('Arial', 14, QFont.Bold))
        self.upload_label.setStyleSheet('color: #2196F3;')
        bandwidth_layout.addWidget(self.upload_label, 0, 1)
        
        # Download speed
        bandwidth_layout.addWidget(QLabel('Download Speed:'), 1, 0)
        self.download_label = QLabel('0.00 MB/s')
        self.download_label.setFont(QFont('Arial', 14, QFont.Bold))
        self.download_label.setStyleSheet('color: #4CAF50;')
        bandwidth_layout.addWidget(self.download_label, 1, 1)
        
        bandwidth_group.setLayout(bandwidth_layout)
        layout.addWidget(bandwidth_group)
        
        # Total traffic group
        traffic_group = QGroupBox('Total Traffic (Since Boot)')
        traffic_layout = QGridLayout()
        
        traffic_layout.addWidget(QLabel('Total Sent:'), 0, 0)
        self.total_sent_label = QLabel('0.00 GB')
        self.total_sent_label.setFont(QFont('Arial', 12))
        traffic_layout.addWidget(self.total_sent_label, 0, 1)
        
        traffic_layout.addWidget(QLabel('Total Received:'), 1, 0)
        self.total_recv_label = QLabel('0.00 GB')
        self.total_recv_label.setFont(QFont('Arial', 12))
        traffic_layout.addWidget(self.total_recv_label, 1, 1)
        
        traffic_layout.addWidget(QLabel('Packets Sent:'), 2, 0)
        self.packets_sent_label = QLabel('0')
        traffic_layout.addWidget(self.packets_sent_label, 2, 1)
        
        traffic_layout.addWidget(QLabel('Packets Received:'), 3, 0)
        self.packets_recv_label = QLabel('0')
        traffic_layout.addWidget(self.packets_recv_label, 3, 1)
        
        traffic_group.setLayout(traffic_layout)
        layout.addWidget(traffic_group)
        
        # Connection summary group
        conn_group = QGroupBox('Connection Summary')
        conn_layout = QGridLayout()
        
        conn_layout.addWidget(QLabel('Established:'), 0, 0)
        self.conn_established_label = QLabel('0')
        self.conn_established_label.setFont(QFont('Arial', 11, QFont.Bold))
        self.conn_established_label.setStyleSheet('color: #4CAF50;')
        conn_layout.addWidget(self.conn_established_label, 0, 1)
        
        conn_layout.addWidget(QLabel('Listening:'), 1, 0)
        self.conn_listen_label = QLabel('0')
        conn_layout.addWidget(self.conn_listen_label, 1, 1)
        
        conn_layout.addWidget(QLabel('Time Wait:'), 2, 0)
        self.conn_timewait_label = QLabel('0')
        conn_layout.addWidget(self.conn_timewait_label, 2, 1)
        
        conn_group.setLayout(conn_layout)
        layout.addWidget(conn_group)
        
        layout.addStretch()
        return widget
        
    def create_interfaces_tab(self):
        """Create network interfaces tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        self.interfaces_table = QTableWidget()
        self.interfaces_table.setColumnCount(5)
        self.interfaces_table.setHorizontalHeaderLabels(['Interface', 'Status', 'IP Address', 'Speed (Mbps)', 'MTU'])
        self.interfaces_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        layout.addWidget(self.interfaces_table)
        return widget
        
    def create_connections_tab(self):
        """Create active connections tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        info_label = QLabel('Active network connections (refreshes every second)')
        info_label.setFont(QFont('Arial', 9))
        layout.addWidget(info_label)
        
        self.connections_table = QTableWidget()
        self.connections_table.setColumnCount(5)
        self.connections_table.setHorizontalHeaderLabels(['Protocol', 'Local Address', 'Remote Address', 'Status', 'PID'])
        self.connections_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        layout.addWidget(self.connections_table)
        return widget
        
    def create_stats_tab(self):
        """Create statistics tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        stats_group = QGroupBox('Error and Drop Statistics')
        stats_layout = QGridLayout()
        
        stats_layout.addWidget(QLabel('Errors In:'), 0, 0)
        self.errin_label = QLabel('0')
        stats_layout.addWidget(self.errin_label, 0, 1)
        
        stats_layout.addWidget(QLabel('Errors Out:'), 1, 0)
        self.errout_label = QLabel('0')
        stats_layout.addWidget(self.errout_label, 1, 1)
        
        stats_layout.addWidget(QLabel('Drops In:'), 2, 0)
        self.dropin_label = QLabel('0')
        stats_layout.addWidget(self.dropin_label, 2, 1)
        
        stats_layout.addWidget(QLabel('Drops Out:'), 3, 0)
        self.dropout_label = QLabel('0')
        stats_layout.addWidget(self.dropout_label, 3, 1)
        
        stats_group.setLayout(stats_layout)
        layout.addWidget(stats_group)
        
        layout.addStretch()
        return widget
        
    def update_data(self):
        """Update all data displays"""
        try:
            # Update status
            internet_status = self.monitor.get_internet_status()
            if internet_status:
                self.status_label.setText('Status: ✓ Connected')
                self.status_label.setStyleSheet('color: #4CAF50; font-weight: bold;')
            else:
                self.status_label.setText('Status: ✗ Disconnected')
                self.status_label.setStyleSheet('color: #F44336; font-weight: bold;')
            
            # Update bandwidth
            upload, download = self.monitor.get_bandwidth_usage()
            self.upload_label.setText(f'{upload:.2f} MB/s')
            self.download_label.setText(f'{download:.2f} MB/s')
            
            # Update total traffic
            traffic = self.monitor.get_total_traffic()
            self.total_sent_label.setText(f"{traffic['bytes_sent']:.2f} GB")
            self.total_recv_label.setText(f"{traffic['bytes_recv']:.2f} GB")
            self.packets_sent_label.setText(f"{traffic['packets_sent']:,}")
            self.packets_recv_label.setText(f"{traffic['packets_recv']:,}")
            
            # Update error stats
            self.errin_label.setText(f"{traffic['errin']:,}")
            self.errout_label.setText(f"{traffic['errout']:,}")
            self.dropin_label.setText(f"{traffic['dropin']:,}")
            self.dropout_label.setText(f"{traffic['dropout']:,}")
            
            # Update connection stats
            conn_stats = self.monitor.get_connection_stats()
            self.conn_established_label.setText(str(conn_stats['ESTABLISHED']))
            self.conn_listen_label.setText(str(conn_stats['LISTEN']))
            self.conn_timewait_label.setText(str(conn_stats['TIME_WAIT']))
            
            # Update interfaces table
            self.update_interfaces_table()
            
            # Update connections table
            self.update_connections_table()
            
            # Update footer
            self.footer_label.setText(f'Last updated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
            
        except Exception as e:
            print(f"Error updating data: {e}")
            
    def update_interfaces_table(self):
        """Update network interfaces table"""
        interfaces = self.monitor.get_network_interfaces()
        self.interfaces_table.setRowCount(len(interfaces))
        
        row = 0
        for name, info in interfaces.items():
            self.interfaces_table.setItem(row, 0, QTableWidgetItem(name))
            
            status = '✓ Up' if info['is_up'] else '✗ Down'
            status_item = QTableWidgetItem(status)
            if info['is_up']:
                status_item.setForeground(QColor('#4CAF50'))
            else:
                status_item.setForeground(QColor('#F44336'))
            self.interfaces_table.setItem(row, 1, status_item)
            
            # Get first IP address
            ip_addr = 'N/A'
            for addr in info['addresses']:
                if 'address' in addr and addr['address']:
                    ip_addr = addr['address']
                    break
            self.interfaces_table.setItem(row, 2, QTableWidgetItem(ip_addr))
            
            self.interfaces_table.setItem(row, 3, QTableWidgetItem(str(info['speed'])))
            self.interfaces_table.setItem(row, 4, QTableWidgetItem(str(info['mtu'])))
            
            row += 1
            
    def update_connections_table(self):
        """Update active connections table"""
        connections = self.monitor.get_active_connections()
        self.connections_table.setRowCount(len(connections))
        
        for row, conn in enumerate(connections):
            protocol = 'TCP' if 'SOCK_STREAM' in conn['type'] else 'UDP'
            self.connections_table.setItem(row, 0, QTableWidgetItem(protocol))
            self.connections_table.setItem(row, 1, QTableWidgetItem(conn['local_addr']))
            self.connections_table.setItem(row, 2, QTableWidgetItem(conn['remote_addr']))
            self.connections_table.setItem(row, 3, QTableWidgetItem(conn['status']))
            self.connections_table.setItem(row, 4, QTableWidgetItem(str(conn['pid']) if conn['pid'] else 'N/A'))

def main():
    app = QApplication(sys.argv)
    window = NetworkMonitorApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
