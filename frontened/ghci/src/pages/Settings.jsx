import { Bell, Lock, Globe, Palette, Database } from 'lucide-react';

const Settings = () => {
  return (
    <div className="settings-page">
      <div className="page-header">
        <h1>Settings</h1>
        <p>Manage your application preferences</p>
      </div>

      <div className="settings-grid">
        <div className="settings-card">
          <div className="settings-icon">
            <Bell size={24} />
          </div>
          <h3>Notifications</h3>
          <p>Configure notification preferences</p>
          <button className="btn-secondary">Configure</button>
        </div>

        <div className="settings-card">
          <div className="settings-icon">
            <Lock size={24} />
          </div>
          <h3>Security</h3>
          <p>Manage security settings and permissions</p>
          <button className="btn-secondary">Configure</button>
        </div>

        <div className="settings-card">
          <div className="settings-icon">
            <Globe size={24} />
          </div>
          <h3>API Integration</h3>
          <p>Configure API keys and webhooks</p>
          <button className="btn-secondary">Configure</button>
        </div>

        <div className="settings-card">
          <div className="settings-icon">
            <Palette size={24} />
          </div>
          <h3>Appearance</h3>
          <p>Customize theme and display options</p>
          <button className="btn-secondary">Configure</button>
        </div>

        <div className="settings-card">
          <div className="settings-icon">
            <Database size={24} />
          </div>
          <h3>Data Management</h3>
          <p>Export and backup your data</p>
          <button className="btn-secondary">Configure</button>
        </div>
      </div>
    </div>
  );
};

export default Settings;
