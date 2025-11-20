import { useState } from 'react';
import { Search, Filter, Download, Eye } from 'lucide-react';

const Verifications = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [filterStatus, setFilterStatus] = useState('all');

  const verifications = [
    {
      id: 'V001',
      customer: 'Alice Johnson',
      type: 'Document + Face',
      status: 'Completed',
      riskScore: 15,
      date: '2025-11-20 10:30',
      duration: '2m 15s'
    },
    {
      id: 'V002',
      customer: 'Bob Smith',
      type: 'Face Verification',
      status: 'Pending',
      riskScore: 45,
      date: '2025-11-20 11:15',
      duration: '1m 30s'
    },
    {
      id: 'V003',
      customer: 'Carol White',
      type: 'Address Verification',
      status: 'Completed',
      riskScore: 10,
      date: '2025-11-20 09:45',
      duration: '3m 00s'
    },
    {
      id: 'V004',
      customer: 'David Brown',
      type: 'Background Check',
      status: 'In Progress',
      riskScore: 50,
      date: '2025-11-20 12:00',
      duration: '5m 20s'
    },
    {
      id: 'V005',
      customer: 'Emma Davis',
      type: 'Document Verification',
      status: 'Flagged',
      riskScore: 85,
      date: '2025-11-20 08:30',
      duration: '2m 45s'
    },
  ];

  const getRiskColor = (score) => {
    if (score < 30) return '#4CAF50';
    if (score < 70) return '#FF9800';
    return '#F44336';
  };

  return (
    <div className="verifications-page">
      <div className="page-header">
        <div>
          <h1>Verifications</h1>
          <p>Track and manage all verification requests</p>
        </div>
      </div>

      <div className="toolbar">
        <div className="search-box">
          <Search size={20} />
          <input
            type="text"
            placeholder="Search verifications..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
        <div className="toolbar-actions">
          <select 
            className="filter-select"
            value={filterStatus}
            onChange={(e) => setFilterStatus(e.target.value)}
          >
            <option value="all">All Status</option>
            <option value="completed">Completed</option>
            <option value="pending">Pending</option>
            <option value="flagged">Flagged</option>
            <option value="in-progress">In Progress</option>
          </select>
          <button className="btn-secondary">
            <Download size={20} />
            Export
          </button>
        </div>
      </div>

      <div className="table-container">
        <table className="data-table">
          <thead>
            <tr>
              <th>Verification ID</th>
              <th>Customer</th>
              <th>Type</th>
              <th>Date & Time</th>
              <th>Duration</th>
              <th>Status</th>
              <th>Risk Score</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {verifications
              .filter(v => 
                (filterStatus === 'all' || v.status.toLowerCase() === filterStatus) &&
                (v.customer.toLowerCase().includes(searchTerm.toLowerCase()) ||
                 v.id.toLowerCase().includes(searchTerm.toLowerCase()))
              )
              .map((verification) => (
                <tr key={verification.id}>
                  <td>{verification.id}</td>
                  <td>{verification.customer}</td>
                  <td>{verification.type}</td>
                  <td>{verification.date}</td>
                  <td>{verification.duration}</td>
                  <td>
                    <span className={`status-badge status-${verification.status.toLowerCase().replace(' ', '-')}`}>
                      {verification.status}
                    </span>
                  </td>
                  <td>
                    <div className="risk-score">
                      <div className="risk-bar">
                        <div 
                          className="risk-fill" 
                          style={{ 
                            width: `${verification.riskScore}%`,
                            backgroundColor: getRiskColor(verification.riskScore)
                          }}
                        />
                      </div>
                      <span style={{ color: getRiskColor(verification.riskScore) }}>
                        {verification.riskScore}
                      </span>
                    </div>
                  </td>
                  <td>
                    <button className="btn-icon" title="View Details">
                      <Eye size={18} />
                    </button>
                  </td>
                </tr>
              ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Verifications;
