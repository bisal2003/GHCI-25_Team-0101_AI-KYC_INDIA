import { BarChart3, TrendingUp, Users, CheckCircle, AlertCircle, Clock } from 'lucide-react';

const Dashboard = () => {
  const stats = [
    { label: 'Total Verifications', value: '1,234', icon: CheckCircle, color: '#4CAF50', change: '+12%' },
    { label: 'Pending Reviews', value: '45', icon: Clock, color: '#FF9800', change: '+5%' },
    { label: 'Active Customers', value: '856', icon: Users, color: '#2196F3', change: '+8%' },
    { label: 'Flagged Cases', value: '12', icon: AlertCircle, color: '#F44336', change: '-3%' },
  ];

  const recentVerifications = [
    { id: '001', customer: 'Alice Johnson', type: 'Document Verification', status: 'Completed', time: '2 mins ago' },
    { id: '002', customer: 'Bob Smith', type: 'Face Verification', status: 'Pending', time: '5 mins ago' },
    { id: '003', customer: 'Carol White', type: 'Address Verification', status: 'Completed', time: '10 mins ago' },
    { id: '004', customer: 'David Brown', type: 'Background Check', status: 'In Progress', time: '15 mins ago' },
    { id: '005', customer: 'Emma Davis', type: 'Document Verification', status: 'Flagged', time: '20 mins ago' },
  ];

  return (
    <div className="dashboard">
      <div className="page-header">
        <h1>Dashboard</h1>
        <p>Overview of KYC verification activities</p>
      </div>

      <div className="stats-grid">
        {stats.map((stat, index) => (
          <div key={index} className="stat-card">
            <div className="stat-icon" style={{ backgroundColor: `${stat.color}20`, color: stat.color }}>
              <stat.icon size={24} />
            </div>
            <div className="stat-content">
              <p className="stat-label">{stat.label}</p>
              <h2 className="stat-value">{stat.value}</h2>
              <span className="stat-change" style={{ color: stat.change.startsWith('+') ? '#4CAF50' : '#F44336' }}>
                {stat.change}
              </span>
            </div>
          </div>
        ))}
      </div>

      <div className="dashboard-content">
        <div className="recent-activity">
          <div className="section-header">
            <h2>Recent Verifications</h2>
            <button className="btn-secondary">View All</button>
          </div>
          <div className="table-container">
            <table className="data-table">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Customer</th>
                  <th>Verification Type</th>
                  <th>Status</th>
                  <th>Time</th>
                </tr>
              </thead>
              <tbody>
                {recentVerifications.map((verification) => (
                  <tr key={verification.id}>
                    <td>#{verification.id}</td>
                    <td>{verification.customer}</td>
                    <td>{verification.type}</td>
                    <td>
                      <span className={`status-badge status-${verification.status.toLowerCase().replace(' ', '-')}`}>
                        {verification.status}
                      </span>
                    </td>
                    <td>{verification.time}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="analytics-widget">
          <h2>Verification Trends</h2>
          <div className="chart-placeholder">
            <BarChart3 size={48} />
            <p>Analytics visualization would appear here</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
