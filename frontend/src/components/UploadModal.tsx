import { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { UploadCloud, CheckCircle, XCircle } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import axios from 'axios';
import toast from 'react-hot-toast';

interface UploadModalProps {
    isOpen: boolean;
    onClose: () => void;
    onSuccess: () => void;
}

export default function UploadModal({ isOpen, onClose, onSuccess }: UploadModalProps) {
    const [files, setFiles] = useState<File[]>([]);
    const [uploading, setUploading] = useState(false);

    const onDrop = useCallback((acceptedFiles: File[]) => {
        setFiles(prev => [...prev, ...acceptedFiles]);
    }, []);

    const { getRootProps, getInputProps, isDragActive } = useDropzone({
        onDrop,
        accept: {
            'image/*': ['.png', '.jpg', '.jpeg'],
            'application/pdf': ['.pdf']
        }
    });

    const removeFile = (index: number) => {
        setFiles(prev => prev.filter((_, i) => i !== index));
    };

    const handleUpload = async () => {
        if (files.length === 0) return;
        setUploading(true);

        let successCount = 0;
        const url = import.meta.env.VITE_API_URL || 'http://localhost:8000';

        for (const file of files) {
            try {
                const formData = new FormData();
                formData.append('file', file);

                // Step 1: Extract (In reality, we want to extract & bulk save)
                const extRes = await axios.post(`${url}/api/v1/cards/upload`, formData);

                if (extRes.data.status === 'success') {
                    // Step 2: Auto-save the extracted data (for simplicity in this flow)
                    const cardData = extRes.data.data;
                    await axios.post(`${url}/api/v1/cards/bulk-save`, [cardData]);
                    successCount++;
                } else {
                    toast.error(`Failed to extract data for ${file.name}`);
                }
            } catch (err) {
                toast.error(`Error uploading ${file.name}`);
            }
        }

        setUploading(false);
        if (successCount > 0) {
            toast.success(`Successfully processed ${successCount} cards`);
            setFiles([]);
            onSuccess();
            onClose();
        }
    };

    if (!isOpen) return null;

    return (
        <AnimatePresence>
            <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                exit={{ opacity: 0 }}
                className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/40 backdrop-blur-sm"
            >
                <motion.div
                    initial={{ scale: 0.95, y: 20 }}
                    animate={{ scale: 1, y: 0 }}
                    exit={{ scale: 0.95, y: 20 }}
                    className="w-full max-w-xl bg-white dark:bg-gray-800 rounded-3xl shadow-2xl overflow-hidden glassmorphism"
                >
                    <div className="p-6 border-b border-gray-100 dark:border-gray-700 flex justify-between items-center">
                        <h2 className="text-xl font-semibold dark:text-white">Upload Cards</h2>
                        <button onClick={onClose} className="p-2 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-full transition-colors dark:text-gray-300">
                            <XCircle size={24} />
                        </button>
                    </div>

                    <div className="p-6">
                        <div
                            {...getRootProps()}
                            className={`border-2 border-dashed rounded-2xl p-10 text-center cursor-pointer transition-colors
                ${isDragActive ? 'border-blue-500 bg-blue-50 dark:bg-blue-900/20' : 'border-gray-300 dark:border-gray-600 hover:bg-gray-50 dark:hover:bg-gray-700/50'}`}
                        >
                            <input {...getInputProps()} />
                            <UploadCloud className="mx-auto text-gray-400 dark:text-gray-500 mb-4" size={48} />
                            <p className="text-gray-600 dark:text-gray-300 font-medium">
                                {isDragActive ? 'Drop files here...' : 'Drag & drop visiting cards here'}
                            </p>
                            <p className="text-sm text-gray-400 dark:text-gray-500 mt-2">Supports JPG, PNG, PDF</p>
                        </div>

                        {files.length > 0 && (
                            <div className="mt-6 space-y-3 max-h-48 overflow-y-auto pr-2 custom-scrollbar">
                                {files.map((file, idx) => (
                                    <div key={idx} className="flex items-center justify-between p-3 bg-gray-50 dark:bg-gray-700/50 rounded-xl">
                                        <span className="text-sm truncate max-w-[80%] dark:text-gray-300">{file.name}</span>
                                        <button onClick={() => removeFile(idx)} className="text-red-500 hover:text-red-600">
                                            <XCircle size={18} />
                                        </button>
                                    </div>
                                ))}
                            </div>
                        )}

                        <button
                            onClick={handleUpload}
                            disabled={files.length === 0 || uploading}
                            className="mt-6 w-full py-3 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white rounded-xl font-medium transition-all disabled:opacity-50 disabled:cursor-not-allowed transform active:scale-[0.98]"
                        >
                            {uploading ? 'Processing...' : `Upload & Extract ${files.length > 0 ? `(${files.length})` : ''}`}
                        </button>
                    </div>
                </motion.div>
            </motion.div>
        </AnimatePresence>
    );
}
