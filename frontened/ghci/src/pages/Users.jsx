import { UserPlus } from 'lucide-react';

const Users = () => {
  const users = [
    { id: 1, name: 'John Doe', email: 'john@shufti.pro', role: 'Admin', status: 'Active' },
    { id: 2, name: 'Jane Smith', email: 'jane@shufti.pro', role: 'Operator', status: 'Active' },
    { id: 3, name: 'Mike Johnson', email: 'mike@shufti.pro', role: 'Viewer', status: 'Inactive' },
  ];

  return (
    <div className="users-page">
      <div className="page-header">
        <div>
          <h1>Users</h1>
          <p>Manage system users and permissions</p>
        </div>
        <button className="btn-primary">
          <UserPlus size={20} />
          Add User
        </button>
      </div>

      <div className="table-container">
        <table className="data-table">
          <thead>
            <tr>
              <th>User ID</th>
              <th>Name</th>
              <th>Email</th>
              <th>Role</th>
              <th>Status</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {users.map((user) => (
              <tr key={user.id}>
                <td>U{user.id.toString().padStart(3, '0')}</td>
                <td>{user.name}</td>
                <td>{user.email}</td>
                <td>
                  <span className="role-badge">{user.role}</span>
                </td>
                <td>
                  <span className={`status-badge status-${user.status.toLowerCase()}`}>
                    {user.status}
                  </span>
                </td>
                <td>
                  <button className="btn-link">Edit</button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Users;
