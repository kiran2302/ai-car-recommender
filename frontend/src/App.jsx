import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Search, Popcorn, Play, Info, Calculator, TrendingDown } from 'lucide-react';
import { motion } from 'framer-motion';
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts';

function App() {
  const [rows, setRows] = useState([]);
  const [filters, setFilters] = useState({
    budget: 0,
    brand: 'Any',
    fuel_type: 'Any',
    body_type: 'Any',
    use_case: 'Any'
  });
  const [options, setOptions] = useState({});
  
  // Evaluation States
  const [evalData, setEvalData] = useState({ brand: 'Toyota', year: 2020, mileage: 45000, asking_price: 18000 });
  const [evalResult, setEvalResult] = useState(null);
  const [isEvaluating, setIsEvaluating] = useState(false);

  useEffect(() => {
    fetchOptions();
    fetchRows();
  }, []);

  const fetchOptions = async () => {
    try {
      const res = await axios.get('http://localhost:8000/filter-options');
      setOptions(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const fetchRows = async (currentFilters = filters) => {
    try {
      const res = await axios.post('http://localhost:8000/rows', currentFilters);
      setRows(res.data.rows);
    } catch (err) {
      console.error(err);
    }
  };

  const evaluatePrice = async (e) => {
    e.preventDefault();
    setIsEvaluating(true);
    setEvalResult(null);
    try {
      const res = await axios.post('http://localhost:8000/evaluate-price', evalData);
      setTimeout(() => { 
         setEvalResult(res.data);
         setIsEvaluating(false);
      }, 700)
    } catch(e) {
      console.error(e);
      setIsEvaluating(false);
    }
  };

  const handleFilterChange = (key, value) => {
    const newFilters = { ...filters, [key]: value };
    setFilters(newFilters);
    fetchRows(newFilters);
  };

  return (
    <div className="min-h-screen font-sans bg-netflix-black text-white">
      {/* Navbar */}
      <nav className="fixed top-0 w-full z-50 bg-gradient-to-b from-black/80 to-transparent px-6 py-4 flex items-center justify-between">
        <div className="flex items-center gap-8">
          <h1 className="text-netflix-red text-2xl font-black tracking-tighter uppercase relative">
             <span className="absolute -top-3 -right-6 text-[10px] text-gray-400 font-bold border border-gray-600 px-1 rounded bg-black/50">PRO</span>
             CarFlix
          </h1>
          <div className="hidden md:flex gap-6 text-sm font-medium ml-4">
            <a href="#" className="hover:text-netflix-gray transition text-white text-shadow-sm">Recommendations</a>
            <a href="#" className="hover:text-netflix-gray transition text-gray-300">Market Analyzer</a>
            <a href="#" className="hover:text-netflix-gray transition text-netflix-red flex items-center gap-1"><TrendingDown className="w-4 h-4"/> Depreciation</a>
          </div>
        </div>
        <div className="flex items-center gap-4">
          <Search className="w-5 h-5 text-gray-200 cursor-pointer hover:text-white transition" />
          <div className="w-8 h-8 rounded bg-netflix-red flex items-center justify-center cursor-pointer shadow-lg hover:bg-red-600 transition">
            <Popcorn className="w-4 h-4 text-white" />
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <div className="relative h-[65vh] w-full">
        <img 
          src="https://wallpaperaccess.com/full/238579.jpg" 
          alt="Hero banner" 
          className="absolute inset-0 w-full h-full object-cover" 
        />
        <div className="absolute inset-0 bg-gradient-to-t from-netflix-black via-black/70 to-transparent" />
        
        <div className="absolute bottom-[20%] left-8 md:left-16 max-w-2xl">
          <h1 className="text-5xl md:text-6xl font-black text-white mb-4 shadow-xl">Outsmart the Market.</h1>
          <p className="text-xl text-gray-200 mb-8 font-medium drop-shadow-md">
            Don't overpay for your next vehicle. Evaluate the fair market price instantly and project its 5-year depreciation.
          </p>
          <div className="flex gap-4">
            <button className="bg-white text-black px-6 py-3 rounded font-bold flex items-center gap-2 hover:bg-gray-200 transition shadow-lg">
              <Play className="w-5 h-5 fill-current" /> Auto-Recommend
            </button>
            <button className="bg-gray-500/40 text-white px-6 py-3 rounded font-bold flex items-center gap-2 hover:bg-gray-500/60 transition backdrop-blur-md shadow-lg border border-white/10">
              <Calculator className="w-5 h-5" /> Deal Evaluator
            </button>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="px-6 md:px-16 -mt-10 relative z-10 pb-20 max-w-7xl mx-auto">
        
        {/* Deal Evaluator Widget */}
        <div className="bg-[#141414] border border-gray-800/80 rounded-xl p-8 mb-16 shadow-2xl relative overflow-hidden flex flex-col md:flex-row gap-10">
          <div className="absolute top-0 left-0 w-1.5 h-full bg-netflix-red shadow-[0_0_15px_rgba(229,9,20,0.5)]" />
          
          {/* Input Form */}
          <div className="flex-1 w-full md:max-w-md">
             <h2 className="text-3xl font-black mb-1 text-white tracking-tight flex items-center gap-2">
               AI Deal Evaluator
             </h2>
             <p className="text-gray-400 mb-8 text-sm leading-relaxed">Found a car online? Enter the details below to check if the asking price is fair, and securely forecast its future financial value.</p>
             
             <form onSubmit={evaluatePrice} className="space-y-5">
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="text-[10px] text-gray-500 uppercase font-black tracking-wider mb-1 block">Brand</label>
                    <select value={evalData.brand} onChange={e => setEvalData({...evalData, brand: e.target.value})} className="w-full bg-[#222] border border-gray-700/50 p-3 rounded outline-none focus:border-netflix-red focus:bg-[#2a2a2a] transition">
                      {["Toyota", "Honda", "Ford", "Tesla", "BMW", "Audi", "Mercedes-Benz", "Volkswagen", "Porsche", "Maserati"].map(b => (
                        <option key={b} value={b}>{b}</option>
                      ))}
                    </select>
                  </div>
                  <div>
                    <label className="text-[10px] text-gray-500 uppercase font-black tracking-wider mb-1 block">Manufacture Year</label>
                    <input type="number" min="1990" max="2025" value={evalData.year} onChange={e => setEvalData({...evalData, year: Number(e.target.value)})} className="w-full bg-[#222] border border-gray-700/50 p-3 rounded outline-none focus:border-netflix-red focus:bg-[#2a2a2a] transition" />
                  </div>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="text-[10px] text-gray-500 uppercase font-black tracking-wider mb-1 block">Mileage (Miles)</label>
                    <input type="number" step="1000" value={evalData.mileage} onChange={e => setEvalData({...evalData, mileage: Number(e.target.value)})} className="w-full bg-[#222] border border-gray-700/50 p-3 rounded outline-none focus:border-netflix-red focus:bg-[#2a2a2a] transition" />
                  </div>
                  <div>
                    <label className="text-[10px] text-netflix-red uppercase font-black tracking-wider mb-1 block">Asking Price ($)</label>
                    <input type="number" step="100" value={evalData.asking_price} onChange={e => setEvalData({...evalData, asking_price: Number(e.target.value)})} className="w-full bg-netflix-red/10 border border-netflix-red/30 p-3 rounded outline-none focus:ring-1 focus:ring-netflix-red text-netflix-red font-bold transition placeholder-red-900" />
                  </div>
                </div>
                <button type="submit" className="w-full bg-white text-black font-black py-3.5 rounded hover:bg-gray-200 transition-all flex justify-center items-center gap-2 mt-4 shadow-[0_0_15px_rgba(255,255,255,0.1)] hover:shadow-[0_0_20px_rgba(255,255,255,0.2)]">
                  {isEvaluating ? <span className="animate-pulse">Analyzing Market Dynamics...</span> : "Analyze Deal & Forecast Value"}
                </button>
             </form>
          </div>

          {/* Results Panel */}
          <div className="flex-1 bg-[#0a0a0a] rounded-lg border border-gray-800 p-6 flex flex-col items-center justify-center min-h-[350px] shadow-inner relative">
             {isEvaluating ? (
                <div className="flex flex-col items-center gap-4">
                  <div className="w-12 h-12 border-4 border-gray-800 border-t-netflix-red rounded-full animate-spin"></div>
                  <p className="text-gray-500 text-sm font-medium animate-pulse">Running Random Forest Matrix...</p>
                </div>
             ) : evalResult ? (
                <motion.div initial={{opacity: 0, y: 10}} animate={{opacity: 1, y: 0}} className="w-full flex flex-col h-full">
                   <div className="text-center mb-4">
                      <h3 className={`text-3xl font-black ${evalResult.color} tracking-tight`}>{evalResult.score}</h3>
                      <p className="text-gray-400 text-xs mt-1">{evalResult.message}</p>
                   </div>
                   
                   <div className="flex justify-center gap-8 mb-6 bg-[#141414] p-4 rounded-lg border border-gray-800">
                      <div className="text-center">
                         <p className="text-gray-500 text-[10px] uppercase font-bold tracking-wider">Asking Price</p>
                         <p className="text-2xl font-black">${evalResult.asking_price.toLocaleString()}</p>
                      </div>
                      <div className="w-px bg-gray-800"></div>
                      <div className="text-center">
                         <p className="text-netflix-red text-[10px] uppercase font-bold tracking-wider">AI Fair Value</p>
                         <p className="text-2xl font-black">${evalResult.predicted_price.toLocaleString()}</p>
                      </div>
                   </div>

                   {/* Depreciation Chart */}
                   {evalResult.depreciation_curve && (
                      <div className="flex-1 w-full min-h-[150px] relative">
                         <p className="text-gray-500 text-[10px] font-bold uppercase tracking-wider mb-2 text-center">5-Year Market Value Forecast</p>
                         <ResponsiveContainer width="100%" height="100%">
                           <AreaChart data={evalResult.depreciation_curve} margin={{ top: 5, right: 0, left: -20, bottom: 0 }}>
                             <defs>
                               <linearGradient id="colorValue" x1="0" y1="0" x2="0" y2="1">
                                 <stop offset="5%" stopColor="#E50914" stopOpacity={0.6}/>
                                 <stop offset="95%" stopColor="#E50914" stopOpacity={0.0}/>
                               </linearGradient>
                             </defs>
                             <CartesianGrid strokeDasharray="3 3" stroke="#222" vertical={false} />
                             <XAxis dataKey="year" stroke="#666" fontSize={10} tickLine={false} axisLine={false} />
                             <YAxis stroke="#666" fontSize={10} tickLine={false} axisLine={false} tickFormatter={(val) => `$${val/1000}k`} />
                             <Tooltip 
                                contentStyle={{ backgroundColor: '#111', borderColor: '#333', borderRadius: '8px', fontSize: '12px', boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.5)' }}
                                itemStyle={{ color: '#fff', fontWeight: 'bold' }}
                                formatter={(value) => [`$${value.toLocaleString()}`, 'Est. Value']}
                                labelStyle={{ color: '#888', marginBottom: '4px' }}
                             />
                             <Area type="monotone" dataKey="value" stroke="#E50914" strokeWidth={3} fillOpacity={1} fill="url(#colorValue)" />
                           </AreaChart>
                         </ResponsiveContainer>
                      </div>
                   )}
                </motion.div>
             ) : (
                <div className="text-center opacity-40 px-8">
                   <TrendingDown className="w-16 h-16 mx-auto mb-4 text-gray-500" />
                   <h3 className="text-xl font-bold text-gray-400">Awaiting Specifications</h3>
                   <p className="text-xs mt-2 text-gray-500 max-w-xs mx-auto">Our Machine Learning model estimates accurate real-time depreciation and charts the vehicle's 5-year future value.</p>
                </div>
             )}
          </div>
        </div>

        {/* Existing Filters Panel */}
        <div className="mb-6 flex gap-2 items-center">
          <h2 className="text-xl font-bold uppercase tracking-wider text-gray-300">Discover Alternatives</h2>
          <div className="flex-1 h-px bg-gradient-to-r from-gray-800 to-transparent ml-4"></div>
        </div>
        
        <div className="bg-[#141414]/90 backdrop-blur border border-gray-800 rounded-lg p-6 mb-12 flex flex-wrap gap-6 items-end shadow-xl">
          <div className="flex flex-col gap-2">
            <label className="text-[10px] text-gray-500 font-bold uppercase tracking-wider">Max Budget</label>
            <input type="number" value={filters.budget || ''} onChange={(e) => handleFilterChange('budget', Number(e.target.value))} placeholder="e.g. 40000" className="bg-[#222] border border-gray-800 text-white p-2.5 rounded outline-none focus:border-netflix-red w-40 font-medium transition" />
          </div>
          <div className="flex flex-col gap-2">
            <label className="text-[10px] text-gray-500 font-bold uppercase tracking-wider">Body Type</label>
            <select value={filters.body_type} onChange={(e) => handleFilterChange('body_type', e.target.value)} className="bg-[#222] border border-gray-800 text-white p-2.5 rounded outline-none focus:border-netflix-red w-40 font-medium transition">
              <option value="Any">All</option>
              {options.body_types?.map(bt => <option key={bt} value={bt}>{bt}</option>)}
            </select>
          </div>
          <div className="flex flex-col gap-2">
            <label className="text-[10px] text-gray-500 font-bold uppercase tracking-wider">Fuel</label>
            <select value={filters.fuel_type} onChange={(e) => handleFilterChange('fuel_type', e.target.value)} className="bg-[#222] border border-gray-800 text-white p-2.5 rounded outline-none focus:border-netflix-red w-40 font-medium transition">
              <option value="Any">All</option>
              {options.fuel_types?.map(ft => <option key={ft} value={ft}>{ft}</option>)}
            </select>
          </div>
          <div className="flex flex-col gap-2">
            <label className="text-[10px] text-gray-500 font-bold uppercase tracking-wider">Use Case</label>
            <select value={filters.use_case} onChange={(e) => handleFilterChange('use_case', e.target.value)} className="bg-[#222] border border-gray-800 text-white p-2.5 rounded outline-none focus:border-netflix-red w-40 font-medium transition">
              <option value="Any">All</option>
              {options.use_cases?.map(uc => <option key={uc} value={uc}>{uc}</option>)}
            </select>
          </div>
        </div>

        {/* Rows */}
        <div className="flex flex-col gap-14">
          {rows.map((row, i) => (
            <div key={i} className="flex flex-col gap-4 relative z-10 w-full">
              <h2 className="text-2xl font-black text-gray-100 px-2 tracking-tight">{row.title}</h2>
              <div className="flex overflow-x-auto gap-4 pb-6 px-2 no-scrollbar scroll-smooth">
                {row.cars.map((car, j) => (
                  <motion.div 
                    key={j} 
                    initial={{ opacity: 0, scale: 0.95 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: j * 0.05 }}
                    className="flex-none w-[280px] bg-[#1a1a1a] border border-gray-800 rounded-lg overflow-hidden relative group cursor-pointer transition-all duration-300 hover:z-20 hover:scale-[1.03] hover:shadow-[0_10px_30px_rgba(0,0,0,0.8)]"
                  >
                    <div className="aspect-video w-full relative overflow-hidden">
                      <img src={car.image_url} alt={car.model} className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110" />
                      <div className="absolute inset-0 bg-gradient-to-t from-[#1a1a1a] via-transparent to-transparent opacity-90 group-hover:opacity-100 transition-opacity duration-300" />
                      
                      {row.title === "Recommended for You" && (
                        <div className="absolute top-3 right-3 bg-green-600 font-black text-[10px] uppercase tracking-wider px-2 py-1 rounded shadow-lg border border-green-500">
                          {car.match_score > 0 ? `${car.match_score}% Match` : 'Top Match'}
                        </div>
                      )}
                    </div>
                    
                    <div className="p-5 flex flex-col gap-1.5 bg-gradient-to-b from-[#1a1a1a] to-[#111]">
                      <h3 className="font-bold text-lg truncate flex justify-between items-end text-white">
                         <span>{car.brand} {car.model}</span>
                         <span className="font-medium text-gray-400 text-xs shadow-inner bg-black/50 border border-gray-800 px-1.5 py-0.5 rounded">'{String(car.year).slice(-2)}</span>
                      </h3>
                      <p className="text-netflix-red font-black tracking-tight text-xl">${car.price.toLocaleString()}</p>
                      
                      <div className="flex flex-wrap gap-1.5 mt-3">
                        <span className="text-[10px] bg-[#222] px-2 py-1 rounded border border-gray-800 text-gray-300 font-bold tracking-wide">{car.body_type}</span>
                        <span className="text-[10px] bg-[#222] px-2 py-1 rounded border border-gray-800 text-gray-300 font-bold tracking-wide">{car.fuel_type}</span>
                        <span className="text-[10px] bg-[#222] px-2 py-1 rounded border border-gray-800 text-gray-300 font-bold tracking-wide">{(car.mileage/1000).toFixed(0)}k mi</span>
                      </div>
                      
                      {car.why_recommended && (
                         <div className="mt-4 text-xs text-gray-300 bg-black/40 p-3 rounded-md line-clamp-2 leading-relaxed border border-gray-800 border-l-netflix-red border-l-2 shadow-inner font-medium">
                           {car.why_recommended}
                         </div>
                      )}
                    </div>
                  </motion.div>
                ))}
              </div>
            </div>
          ))}
          {rows.length === 0 && (
            <div className="text-gray-500 py-12 flex justify-center text-lg animate-pulse font-bold tracking-wider uppercase">Gathering Intel...</div>
          )}
        </div>

      </div>
    </div>
  );
}

export default App;
