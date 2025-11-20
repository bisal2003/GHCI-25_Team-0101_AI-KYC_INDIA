import { Check } from 'lucide-react';

const VerificationCard = ({ icon, title, description, isSelected, onClick }) => {
  return (
    <div 
      className={`verification-card ${isSelected ? 'selected' : ''}`}
      onClick={onClick}
    >
      {isSelected && (
        <div className="check-mark">
          <Check size={20} />
        </div>
      )}
      <div className="card-icon">
        {icon}
      </div>
      <h3 className="card-title">{title}</h3>
      <p className="card-description">{description}</p>
    </div>
  );
};

export default VerificationCard;
