interface PainPoint {
  category: string;
  pain_point: string;
  description: string;
}

interface PainPointListProps {
  painPoints: PainPoint[];
}

export default function PainPointList({ painPoints }: PainPointListProps) {
  return (
    <div className="space-y-4">
      <h3 className="text-xl font-bold text-gray-900 mb-4">
        Identified Pain Points
      </h3>
      {painPoints.map((point, index) => (
        <div 
          key={index} 
          className="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition-shadow border-l-4 border-blue-500"
        >
          <div className="flex items-start gap-4">
            <div className="flex-shrink-0">
              <div className="w-12 h-12 bg-gradient-to-br from-blue-500 to-purple-600 rounded-full flex items-center justify-center text-white font-bold">
                {index + 1}
              </div>
            </div>
            <div className="flex-1">
              <div className="flex items-center gap-2 mb-2">
                <span className="inline-block px-3 py-1 bg-blue-100 text-blue-800 text-xs font-semibold rounded-full">
                  {point.category}
                </span>
              </div>
              <h4 className="text-lg font-semibold text-gray-900 mb-2">
                {point.pain_point}
              </h4>
              <p className="text-gray-600">
                {point.description}
              </p>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
}
