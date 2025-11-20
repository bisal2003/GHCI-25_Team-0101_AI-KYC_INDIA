import { useState } from 'react';
import { Search, Filter, UserPlus, Download } from 'lucide-react';

const Customers = () => {
  const [searchTerm, setSearchTerm] = useState('');

  const customers = [
    { 
      id: 'C001', 
      name: 'Alice Johnson', 
      email: 'alice.j@email.com', 
      phone: '+1 234-567-8901',
      status: 'Verified', 
      joinDate: '2025-11-15',
      riskLevel: 'Low'
    },
    { 
      id: 'C002', 
      name: 'Bob Smith', 
      email: 'bob.smith@email.com', 
      phone: '+1 234-567-8902',
      status: 'Pending', 
      joinDate: '2025-11-18',
      riskLevel: 'Medium'
    },
    { 
      id: 'C003', 
      name: 'Carol White', 
      email: 'carol.w@email.com', 
      phone: '+1 234-567-8903',
      status: 'Verified', 
      joinDate: '2025-11-10',
      riskLevel: 'Low'
    },
    { 
      id: 'C004', 
      name: 'David Brown', 
      email: 'david.b@email.com', 
      phone: '+1 234-567-8904',
      status: 'In Review', 
      joinDate: '2025-11-19',
      riskLevel: 'Medium'
    },
    { 
      id: 'C005', 
      name: 'Emma Davis', 
      email: 'emma.d@email.com', 
      phone: '+1 234-567-8905',
      status: 'Flagged', 
      joinDate: '2025-11-17',
      riskLevel: 'High'
    },
  ];

  return (
    <div className="customers-page">
      <div className="page-header">
        <div>
          <h1>Customers</h1>
          <p>Manage and view customer information</p>
        </div>
        <button className="btn-primary">
          <UserPlus size={20} />
          Add Customer
        </button>
      </div>

      <div className="toolbar">
        <div className="search-box">
          <Search size={20} />
          <input
            type="text"
            placeholder="Search customers..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
        <div className="toolbar-actions">
          <button className="btn-secondary">
            <Filter size={20} />
            Filter
          </button>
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
              <th>Customer ID</th>
              <th>Name</th>
              <th>Email</th>
              <th>Phone</th>
              <th>Join Date</th>
              <th>Status</th>
              <th>Risk Level</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {customers
              .filter(customer => 
                customer.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
                customer.email.toLowerCase().includes(searchTerm.toLowerCase())
              )
              .map((customer) => (
                <tr key={customer.id}>
                  <td>{customer.id}</td>
                  <td>{customer.name}</td>
                  <td>{customer.email}</td>
                  <td>{customer.phone}</td>
                  <td>{customer.joinDate}</td>
                  <td>
                    <span className={`status-badge status-${customer.status.toLowerCase().replace(' ', '-')}`}>
                      {customer.status}
                    </span>
                  </td>
                  <td>
                    <span className={`risk-badge risk-${customer.riskLevel.toLowerCase()}`}>
                      {customer.riskLevel}
                    </span>
                  </td>
                  <td>
                    <button className="btn-link">View Details</button>
                  </td>
                </tr>
              ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Customers;
