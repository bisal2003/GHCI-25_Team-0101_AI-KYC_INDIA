import { useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { 
  LayoutDashboard, 
  Users, 
  CheckSquare, 
  FileCheck, 
  Building2, 
  Search, 
  CreditCard, 
  Settings, 
  UserCircle, 
  LogOut,
  RefreshCw
} from 'lucide-react';

const Sidebar = () => {
  const location = useLocation();
  const [environment, setEnvironment] = useState('Production Environment');

  const navItems = [
    { path: '/', icon: LayoutDashboard, label: 'Dashboard' },
    { path: '/customers', icon: Users, label: 'Customers' },
    { path: '/verifications', icon: CheckSquare, label: 'Verifications' },
    { path: '/kyc-aml', icon: FileCheck, label: 'KYC/AML' },
    { path: '/aml-business', icon: Building2, label: 'AML for Business' },
    { path: '/kyb', icon: Search, label: 'KYB' },
    { path: '/billing', icon: CreditCard, label: 'Billing' },
    { path: '/settings', icon: Settings, label: 'Settings' },
    { path: '/users', icon: UserCircle, label: 'Users' },
  ];

  const isActive = (path) => location.pathname === path;

  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <div className="logo">
          <div className="logo-icon">
            <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="2"/>
              <path d="M12 6L12 12L16 16" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
            </svg>
          </div>
          <span className="logo-text">ShuftiPro</span>
        </div>
        <div className="user-profile">
          <UserCircle size={24} />
          <span>John Doe</span>
        </div>
      </div>

      <div className="environment-selector">
        <button className="environment-btn">
          <span>{environment}</span>
          <RefreshCw size={16} />
        </button>
      </div>

      <nav className="sidebar-nav">
        {navItems.map((item) => (
          <Link
            key={item.path}
            to={item.path}
            className={`nav-item ${isActive(item.path) ? 'active' : ''}`}
          >
            <item.icon size={20} />
            <span>{item.label}</span>
          </Link>
        ))}
      </nav>

      <div className="sidebar-footer">
        <button className="nav-item logout-btn">
          <LogOut size={20} />
          <span>Logout</span>
        </button>
      </div>
    </div>
  );
};

export default Sidebar;
