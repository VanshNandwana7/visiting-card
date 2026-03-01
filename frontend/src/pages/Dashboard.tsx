import { useEffect, useState } from 'react';
import axios from 'axios';
import { useAuth } from '../context/AuthContext';
import { Download, Plus, LogOut, Moon, Sun, Monitor } from 'lucide-react';
import { useTheme } from '../context/ThemeContext';
import UploadModal from '../components/UploadModal';
import { motion } from 'framer-motion';

export default function Dashboard() {
    const [cards, setCards] = useState<any[]>([]);
    const [isUploadOpen, setIsUploadOpen] = useState(false);
    const { logout, token } = useAuth();
    const { theme, setTheme, isDark } = useTheme();

    const url = import.meta.env.VITE_API_URL || 'http://localhost:8000';

    const fetchCards = async () => {
        try {
            const res = await axios.get(`${url}/api/v1/cards/?limit=100`);
            setCards(res.data);
        } catch (err) {
            console.error(err);
        }
    };

    useEffect(() => {
        fetchCards();
    }, []);

    const handleDownload = async () => {
        try {
            window.open(`${url}/api/v1/excel/download?token=${token}`, '_blank');
        } catch (err) {
            console.error('Download failed', err);
        }
    };

    return (
        <div className="min-h-screen bg-gray-50 dark:bg-gray-900 transition-colors">
            <header className="sticky top-0 z-30 bg-white/70 dark:bg-gray-800/70 backdrop-blur-xl border-b border-gray-200 dark:border-gray-700">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <div className="flex justify-between items-center h-16">
                        <h1 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-500 to-purple-600">CardExtractor Admin</h1>

                        <div className="flex items-center gap-4">
                            <div className="flex gap-1 bg-gray-100 dark:bg-gray-800 p-1 rounded-full">
                                <button onClick={() => setTheme('light')} className={`p-1.5 rounded-full ${theme === 'light' ? 'bg-white dark:bg-gray-600 shadow-sm' : 'text-gray-500'}`}><Sun size={16} /></button>
                                <button onClick={() => setTheme('dark')} className={`p-1.5 rounded-full ${theme === 'dark' ? 'bg-white dark:bg-gray-600 shadow-sm' : 'text-gray-500'}`}><Moon size={16} /></button>
                                <button onClick={() => setTheme('system')} className={`p-1.5 rounded-full ${theme === 'system' ? 'bg-white dark:bg-gray-600 shadow-sm' : 'text-gray-500'}`}><Monitor size={16} /></button>
                            </div>
                            <button onClick={logout} className="p-2 text-gray-500 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-full transition-colors">
                                <LogOut size={20} />
                            </button>
                        </div>
                    </div>
                </div>
            </header>

            <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <div className="flex justify-between items-center mb-8">
                    <div>
                        <h2 className="text-2xl font-semibold text-gray-900 dark:text-white">Extracted Cards</h2>
                        <p className="text-gray-500 dark:text-gray-400 mt-1">Review and manage your visiting card database.</p>
                    </div>
                    <div className="flex gap-3">
                        <button
                            onClick={handleDownload}
                            className="px-4 py-2 bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 rounded-xl font-medium text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-700 transition flex items-center gap-2"
                        >
                            <Download size={18} />
                            Export Excel
                        </button>
                        <button
                            onClick={() => setIsUploadOpen(true)}
                            className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-xl font-medium transition flex items-center gap-2 transform active:scale-95"
                        >
                            <Plus size={18} />
                            Upload Cards
                        </button>
                    </div>
                </div>

                <motion.div
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="bg-white dark:bg-gray-800 shadow-sm border border-gray-200 dark:border-gray-700 rounded-2xl overflow-hidden"
                >
                    <div className="overflow-x-auto">
                        <table className="min-w-full divide-y divide-gray-200 dark:divide-gray-700">
                            <thead className="bg-gray-50 dark:bg-gray-800/50">
                                <tr>
                                    <th className="px-6 py-4 text-left text-xs font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider">Serial</th>
                                    <th className="px-6 py-4 text-left text-xs font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider">Company</th>
                                    <th className="px-6 py-4 text-left text-xs font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider">Contact</th>
                                    <th className="px-6 py-4 text-left text-xs font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider">Category</th>
                                    <th className="px-6 py-4 text-left text-xs font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider">Date</th>
                                </tr>
                            </thead>
                            <tbody className="bg-white dark:bg-gray-800 divide-y divide-gray-200 dark:divide-gray-700">
                                {cards.map((card) => (
                                    <tr key={card.id} className="hover:bg-gray-50 dark:hover:bg-gray-700/50 transition-colors">
                                        <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900 dark:text-white">
                                            {card.serial_number}
                                        </td>
                                        <td className="px-6 py-4 whitespace-nowrap">
                                            <div className="text-sm font-medium text-gray-900 dark:text-white">{card.company_name || '-'}</div>
                                            <div className="text-sm text-gray-500 dark:text-gray-400 truncate max-w-[200px]">{card.city || ''} {card.state || ''}</div>
                                        </td>
                                        <td className="px-6 py-4 whitespace-nowrap">
                                            <div className="text-sm text-gray-900 dark:text-white">{card.owner_name || '-'}</div>
                                            <div className="text-sm text-gray-500 dark:text-gray-400">{card.phone_numbers || card.email || '-'}</div>
                                        </td>
                                        <td className="px-6 py-4 whitespace-nowrap">
                                            <span className="px-3 py-1 inline-flex text-xs leading-5 font-semibold rounded-full bg-blue-100 text-blue-800 dark:bg-blue-900/30 dark:text-blue-300">
                                                {card.category || 'Uncategorized'}
                                            </span>
                                        </td>
                                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500 dark:text-gray-400">
                                            {new Date(card.created_at).toLocaleDateString()}
                                        </td>
                                    </tr>
                                ))}
                            </tbody>
                        </table>

                        {cards.length === 0 && (
                            <div className="p-12 text-center">
                                <p className="text-gray-500 dark:text-gray-400 text-lg">No cards extracted yet. Start by uploading some visiting cards.</p>
                            </div>
                        )}
                    </div>
                </motion.div>
            </main>

            <UploadModal
                isOpen={isUploadOpen}
                onClose={() => setIsUploadOpen(false)}
                onSuccess={fetchCards}
            />
        </div>
    );
}
