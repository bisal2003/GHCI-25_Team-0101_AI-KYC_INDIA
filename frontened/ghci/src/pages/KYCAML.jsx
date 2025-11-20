import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import VerificationCard from '../components/VerificationCard';
import { 
  User, 
  FileText, 
  MapPin, 
  FileSignature, 
  Shield, 
  Building 
} from 'lucide-react';

const KYCAML = () => {
  const navigate = useNavigate();
  const [selectedVerifications, setSelectedVerifications] = useState([]);

  const verificationTypes = [
    {
      id: 'face',
      icon: <User size={48} />,
      title: 'Face Verification',
      description: 'Verify via Live Image or Uploaded Selfie'
    },
    {
      id: 'document',
      icon: <FileText size={48} />,
      title: 'Document Verification',
      description: 'Verify Identity via an Authentic Document'
    },
    {
      id: 'address',
      icon: <MapPin size={48} />,
      title: 'Address Verification',
      description: 'Verify Address via an Authentic Document'
    },
    {
      id: 'consent',
      icon: <FileSignature size={48} />,
      title: 'Consent Verification',
      description: 'Verify via Handwritten or Printed note'
    },
    {
      id: '2fa',
      icon: <Shield size={48} />,
      title: '2 Factor Authentication',
      description: 'Verify Phone Number via a customized code'
    },
    {
      id: 'background',
      icon: <Building size={48} />,
      title: 'Background/AML Checks',
      description: 'Screen users from Sanction lists & databases'
    }
  ];

  const handleCardClick = (id) => {
    setSelectedVerifications(prev => {
      if (prev.includes(id)) {
        return prev.filter(item => item !== id);
      } else {
        return [...prev, id];
      }
    });
  };

  const handleNext = () => {
    if (selectedVerifications.length > 0) {
      // Navigate to verification process or next step
      console.log('Selected verifications:', selectedVerifications);
      // You can navigate to a verification process page
      // navigate('/verification-process');
    }
  };

  return (
    <div className="kyc-aml-page">
      <div className="page-header">
        <h1>KYC/AML</h1>
        <p>Select verification methods for customer onboarding</p>
      </div>

      <div className="verification-grid">
        {verificationTypes.map((type) => (
          <VerificationCard
            key={type.id}
            icon={type.icon}
            title={type.title}
            description={type.description}
            isSelected={selectedVerifications.includes(type.id)}
            onClick={() => handleCardClick(type.id)}
          />
        ))}
      </div>

      <div className="action-footer">
        <button 
          className="btn-primary next-btn"
          onClick={handleNext}
          disabled={selectedVerifications.length === 0}
        >
          Next
        </button>
      </div>

      <footer className="page-footer">
        Shufti Pro © All Rights Reserved
      </footer>
    </div>
  );
};

export default KYCAML;
