import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Layout from './components/Layout';
import Dashboard from './pages/Dashboard';
import Customers from './pages/Customers';
import Verifications from './pages/Verifications';
import KYCAML from './pages/KYCAML';
import AMLBusiness from './pages/AMLBusiness';
import KYB from './pages/KYB';
import Billing from './pages/Billing';
import Settings from './pages/Settings';
import Users from './pages/Users';
import './App.css';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Dashboard />} />
          <Route path="customers" element={<Customers />} />
          <Route path="verifications" element={<Verifications />} />
          <Route path="kyc-aml" element={<KYCAML />} />
          <Route path="aml-business" element={<AMLBusiness />} />
          <Route path="kyb" element={<KYB />} />
          <Route path="billing" element={<Billing />} />
          <Route path="settings" element={<Settings />} />
          <Route path="users" element={<Users />} />
        </Route>
      </Routes>
    </Router>
  );
}

export default App;
