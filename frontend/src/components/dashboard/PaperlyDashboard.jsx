import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '@/contexts/AuthContext';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { 
  FileText, 
  Upload, 
  Search,
  Download,
  BookOpen,
  Brain,
  GitCompare,
  FileCheck,
  Sparkles,
  TrendingUp,
  Code2,
  AlertCircle,
  CheckCircle,
  Clock,
  ArrowLeft,
  Trash2,
  Eye,
  Layers,
  Zap
} from 'lucide-react';
import LoadingSpinner from '@/components/LoadingSpinner';
import { Alert, AlertDescription, AlertTitle } from '@/components/ui/alert';

const PaperlyDashboard = () => {
  const { user: authUser, isAuthenticated } = useAuth();
  const navigate = useNavigate();
  
  // State management
  const [activeTab, setActiveTab] = useState('home');
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState([]);
  const [analyzedPapers, setAnalyzedPapers] = useState([]);
  const [selectedPaper, setSelectedPaper] = useState(null);
  const [selectedFile, setSelectedFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [comparisonResults, setComparisonResults] = useState(null);
  const [selectedPapersForComparison, setSelectedPapersForComparison] = useState([]);
  
  // New state for direct comparison without analysis
  const [papersForDirectComparison, setPapersForDirectComparison] = useState([]);
  const [uploadingForComparison, setUploadingForComparison] = useState(false);
  
  // Load analyzed papers from localStorage on mount
  useEffect(() => {
    const stored = localStorage.getItem('paperly_analyzed_papers');
    if (stored) {
      setAnalyzedPapers(JSON.parse(stored));
    }
  }, []);

  // Redirect if not authenticated
  useEffect(() => {
    if (!isAuthenticated) {
      navigate('/login');
    }
  }, [isAuthenticated, navigate]);

  // Handle ArXiv search
  const handleSearchArxiv = async () => {
    if (!searchQuery.trim()) return;
    
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/paperly/search', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query: searchQuery, limit: 10 })
      });
      
      if (response.ok) {
        const data = await response.json();
        setSearchResults(data.results || []);
        setActiveTab('search-results');
      } else {
        alert('Failed to search papers');
      }
    } catch (error) {
      console.error('Search error:', error);
      alert('Error searching papers. Make sure the backend is running.');
    } finally {
      setLoading(false);
    }
  };

  // Handle paper download
  const handleDownloadPaper = async (paper) => {
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/paperly/download', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ paper_info: paper })
      });
      
      if (response.ok) {
        const data = await response.json();
        alert(`Paper downloaded successfully!\nPath: ${data.filepath}`);
        // Optionally auto-analyze after download
        if (confirm('Would you like to analyze this paper now?')) {
          analyzeDownloadedPaper(data.filepath);
        }
      } else {
        alert('Failed to download paper');
      }
    } catch (error) {
      console.error('Download error:', error);
      alert('Error downloading paper');
    } finally {
      setLoading(false);
    }
  };

  // Handle file upload
  const handleFileUpload = async (event) => {
    const file = event.target.files[0];
    if (!file || !file.name.toLowerCase().endsWith('.pdf')) {
      alert('Please select a PDF file');
      return;
    }
    
    setSelectedFile(file);
  };

  // Analyze uploaded file
  const handleAnalyzeUpload = async () => {
    if (!selectedFile) {
      alert('Please select a file first');
      return;
    }

    setLoading(true);
    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
      const response = await fetch('http://localhost:8000/api/paperly/analyze', {
        method: 'POST',
        body: formData
      });

      if (response.ok) {
        const data = await response.json();
        setAnalysisResult(data.analysis);
        
        // Save to analyzed papers
        const newPaper = {
          id: Date.now(),
          filename: selectedFile.name,
          analysis: data.analysis,
          analyzedAt: new Date().toISOString()
        };
        
        const updatedPapers = [...analyzedPapers, newPaper];
        setAnalyzedPapers(updatedPapers);
        localStorage.setItem('paperly_analyzed_papers', JSON.stringify(updatedPapers));
        
        setActiveTab('analysis-result');
        setSelectedFile(null);
      } else {
        alert('Failed to analyze paper');
      }
    } catch (error) {
      console.error('Analysis error:', error);
      alert('Error analyzing paper');
    } finally {
      setLoading(false);
    }
  };

  // Analyze downloaded paper
  const analyzeDownloadedPaper = async (filepath) => {
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/paperly/analyze_path', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ filepath })
      });

      if (response.ok) {
        const data = await response.json();
        setAnalysisResult(data.analysis);
        
        // Save to analyzed papers
        const newPaper = {
          id: Date.now(),
          filename: filepath.split('\\').pop().split('/').pop(),
          filepath: filepath,
          analysis: data.analysis,
          analyzedAt: new Date().toISOString()
        };
        
        const updatedPapers = [...analyzedPapers, newPaper];
        setAnalyzedPapers(updatedPapers);
        localStorage.setItem('paperly_analyzed_papers', JSON.stringify(updatedPapers));
        
        setActiveTab('analysis-result');
      } else {
        alert('Failed to analyze paper');
      }
    } catch (error) {
      console.error('Analysis error:', error);
      alert('Error analyzing paper');
    } finally {
      setLoading(false);
    }
  };

  // Toggle paper selection for comparison
  const togglePaperSelection = (paperId) => {
    setSelectedPapersForComparison(prev => {
      if (prev.includes(paperId)) {
        return prev.filter(id => id !== paperId);
      } else {
        return [...prev, paperId];
      }
    });
  };

  // Select all papers for comparison
  const selectAllPapers = () => {
    setSelectedPapersForComparison(analyzedPapers.map(p => p.id));
  };

  // Clear all selections
  const clearAllSelections = () => {
    setSelectedPapersForComparison([]);
  };

  // Compare selected papers
  const handleComparePapers = async () => {
    const papersToCompare = selectedPapersForComparison.length > 0
      ? analyzedPapers.filter(p => selectedPapersForComparison.includes(p.id))
      : analyzedPapers;

    if (papersToCompare.length < 2) {
      alert('Please select at least 2 papers to compare');
      return;
    }

    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/paperly/compare', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ papers: papersToCompare })
      });

      if (response.ok) {
        const data = await response.json();
        setComparisonResults(data.comparison);
        setActiveTab('comparison');
      } else {
        alert('Failed to compare papers');
      }
    } catch (error) {
      console.error('Comparison error:', error);
      alert('Error comparing papers');
    } finally {
      setLoading(false);
    }
  };

  // Delete analyzed paper
  const handleDeletePaper = (paperId) => {
    if (confirm('Are you sure you want to delete this paper analysis?')) {
      const updated = analyzedPapers.filter(p => p.id !== paperId);
      setAnalyzedPapers(updated);
      localStorage.setItem('paperly_analyzed_papers', JSON.stringify(updated));
    }
  };

  // View paper details
  const handleViewPaper = (paper) => {
    setSelectedPaper(paper);
    setAnalysisResult(paper.analysis);
    setActiveTab('analysis-result');
  };

  // Handle multiple file uploads for direct comparison
  const handleMultipleFilesForComparison = (event) => {
    const files = Array.from(event.target.files);
    const pdfFiles = files.filter(file => file.name.toLowerCase().endsWith('.pdf'));
    
    if (pdfFiles.length < 2) {
      alert('Please select at least 2 PDF files to compare');
      return;
    }
    
    setPapersForDirectComparison(pdfFiles);
  };

  // Remove a paper from comparison list
  const removePaperFromComparison = (index) => {
    setPapersForDirectComparison(prev => prev.filter((_, i) => i !== index));
  };

  // Clear all papers for comparison
  const clearComparisonPapers = () => {
    setPapersForDirectComparison([]);
  };

  // Compare papers directly without analyzing first
  const handleDirectComparison = async () => {
    if (papersForDirectComparison.length < 2) {
      alert('Please upload at least 2 papers to compare');
      return;
    }

    setUploadingForComparison(true);
    setLoading(true);

    try {
      // Upload and analyze all papers for comparison
      const formData = new FormData();
      papersForDirectComparison.forEach((file, index) => {
        formData.append('files', file);
      });

      const response = await fetch('http://localhost:8000/api/paperly/compare_multiple', {
        method: 'POST',
        body: formData
      });

      if (response.ok) {
        const data = await response.json();
        setComparisonResults(data.comparison);
        setActiveTab('comparison');
        
        // Optionally save these papers to library
        if (confirm('Would you like to save these papers to your library?')) {
          const newPapers = data.papers.map((paper, index) => ({
            id: Date.now() + index,
            filename: papersForDirectComparison[index].name,
            analysis: paper.analysis,
            analyzedAt: new Date().toISOString()
          }));
          
          const updatedPapers = [...analyzedPapers, ...newPapers];
          setAnalyzedPapers(updatedPapers);
          localStorage.setItem('paperly_analyzed_papers', JSON.stringify(updatedPapers));
        }
        
        clearComparisonPapers();
      } else {
        const error = await response.json();
        alert(`Failed to compare papers: ${error.detail || 'Unknown error'}`);
      }
    } catch (error) {
      console.error('Comparison error:', error);
      alert('Error comparing papers. Please try again.');
    } finally {
      setLoading(false);
      setUploadingForComparison(false);
    }
  };

  if (loading) {
    return <LoadingSpinner message="Processing..." />;
  }

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b border-border bg-card/50 backdrop-blur-sm sticky top-0 z-40">
        <div className="container mx-auto px-4 py-3">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <Button variant="ghost" size="sm" onClick={() => navigate('/dashboard')}>
                <ArrowLeft className="h-4 w-4 mr-2" />
                Back to Dashboard
              </Button>
              <div className="w-8 h-8 bg-gradient-to-br from-purple-500 to-blue-500 rounded-lg flex items-center justify-center">
                <BookOpen className="h-4 w-4 text-white" />
              </div>
              <div>
                <h1 className="text-lg font-semibold">Paperly Research Analyzer</h1>
                <p className="text-xs text-muted-foreground">AI-Powered Research Paper Analysis</p>
              </div>
            </div>

            <div className="flex items-center space-x-4">
              <Badge variant="secondary">
                {analyzedPapers.length} Papers Analyzed
              </Badge>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-6">
        <Tabs value={activeTab} onValueChange={setActiveTab} className="w-full">
          <TabsList className="grid w-full grid-cols-7">
            <TabsTrigger value="home">Home</TabsTrigger>
            <TabsTrigger value="search">Search ArXiv</TabsTrigger>
            <TabsTrigger value="upload">Upload & Analyze</TabsTrigger>
            <TabsTrigger value="library">My Library</TabsTrigger>
            <TabsTrigger value="direct-compare">
              <GitCompare className="h-4 w-4 mr-2" />
              Compare Papers
            </TabsTrigger>
            <TabsTrigger value="analysis-result" disabled={!analysisResult}>
              Analysis
            </TabsTrigger>
            <TabsTrigger value="comparison" disabled={!comparisonResults}>
              Results
            </TabsTrigger>
          </TabsList>

          {/* Home Tab */}
          <TabsContent value="home">
            <div className="space-y-6">
              {/* Welcome Card */}
              <Card className="bg-gradient-to-br from-purple-500/10 to-blue-500/10 border-purple-200">
                <CardHeader>
                  <CardTitle className="text-2xl">Welcome to Paperly</CardTitle>
                  <CardDescription className="text-base">
                    AI-powered research paper analyzer with NLP capabilities
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <p className="text-muted-foreground mb-6">
                    Paperly helps you analyze research papers, extract key insights, detect domains, and generate implementation plans - all powered by advanced NLP algorithms. No API keys required, completely free to use.
                  </p>
                  
                  <div className="space-y-4">
                    <div className="space-y-2">
                      <h4 className="font-semibold">Key Features:</h4>
                      <ul className="list-disc list-inside space-y-1 text-sm text-muted-foreground">
                        <li><strong>100% Free:</strong> No API keys or subscriptions required</li>
                        <li><strong>Fast Analysis:</strong> Get results in 5-20 seconds</li>
                        <li><strong>NLP Powered:</strong> Advanced natural language processing for accurate insights</li>
                        <li><strong>Offline Ready:</strong> Works locally without internet (after initial setup)</li>
                      </ul>
                    </div>
                  </div>
                </CardContent>
              </Card>

              {/* Quick Access Feature Cards */}
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                <Card 
                  className="cursor-pointer hover:shadow-lg transition-all duration-200 hover:border-purple-300 bg-gradient-to-br from-purple-50 to-white dark:from-purple-950/20 dark:to-background"
                  onClick={() => setActiveTab('search')}
                >
                  <CardContent className="p-6">
                    <div className="flex flex-col items-center text-center space-y-3">
                      <div className="w-14 h-14 bg-purple-500 rounded-full flex items-center justify-center shadow-lg">
                        <Search className="h-7 w-7 text-white" />
                      </div>
                      <h3 className="font-semibold text-lg">Search ArXiv</h3>
                      <p className="text-xs text-muted-foreground">
                        Find and download research papers from arXiv database using keywords
                      </p>
                    </div>
                  </CardContent>
                </Card>

                <Card 
                  className="cursor-pointer hover:shadow-lg transition-all duration-200 hover:border-blue-300 bg-gradient-to-br from-blue-50 to-white dark:from-blue-950/20 dark:to-background"
                  onClick={() => setActiveTab('upload')}
                >
                  <CardContent className="p-6">
                    <div className="flex flex-col items-center text-center space-y-3">
                      <div className="w-14 h-14 bg-blue-500 rounded-full flex items-center justify-center shadow-lg">
                        <Upload className="h-7 w-7 text-white" />
                      </div>
                      <h3 className="font-semibold text-lg">Upload PDF</h3>
                      <p className="text-xs text-muted-foreground">
                        Upload your own research papers for AI-powered analysis and insights
                      </p>
                    </div>
                  </CardContent>
                </Card>

                <Card 
                  className="cursor-pointer hover:shadow-lg transition-all duration-200 hover:border-green-300 bg-gradient-to-br from-green-50 to-white dark:from-green-950/20 dark:to-background"
                  onClick={() => setActiveTab('library')}
                >
                  <CardContent className="p-6">
                    <div className="flex flex-col items-center text-center space-y-3">
                      <div className="w-14 h-14 bg-green-500 rounded-full flex items-center justify-center shadow-lg">
                        <FileText className="h-7 w-7 text-white" />
                      </div>
                      <h3 className="font-semibold text-lg">My Library</h3>
                      <p className="text-xs text-muted-foreground">
                        Access all your analyzed papers ({analyzedPapers.length} papers stored)
                      </p>
                    </div>
                  </CardContent>
                </Card>

                <Card 
                  className="cursor-pointer hover:shadow-lg transition-all duration-200 hover:border-orange-300 bg-gradient-to-br from-orange-50 to-white dark:from-orange-950/20 dark:to-background"
                  onClick={() => setActiveTab('direct-compare')}
                >
                  <CardContent className="p-6">
                    <div className="flex flex-col items-center text-center space-y-3">
                      <div className="w-14 h-14 bg-orange-500 rounded-full flex items-center justify-center shadow-lg">
                        <GitCompare className="h-7 w-7 text-white" />
                      </div>
                      <h3 className="font-semibold text-lg">Compare Papers</h3>
                      <p className="text-xs text-muted-foreground">
                        Upload any papers to compare directly - no analysis needed first!
                      </p>
                    </div>
                  </CardContent>
                </Card>
              </div>

              {/* How It Works */}
              <Card className="border-2">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <BookOpen className="h-5 w-5 text-purple-500" />
                    How It Works
                  </CardTitle>
                  <CardDescription>Follow these simple steps to analyze research papers</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-6">
                    {/* Step 1 */}
                    <div className="flex gap-4">
                      <div className="flex-shrink-0 w-8 h-8 bg-purple-500 text-white rounded-full flex items-center justify-center font-bold">
                        1
                      </div>
                      <div className="space-y-2 flex-1">
                        <h4 className="font-semibold text-base">Search ArXiv or Upload PDF</h4>
                        <p className="text-sm text-muted-foreground">
                          Start by either searching for papers on ArXiv using keywords (e.g., "machine learning", "neural networks") or upload your own PDF file from your computer.
                        </p>
                        <Button 
                          variant="outline" 
                          size="sm"
                          onClick={() => setActiveTab('search')}
                        >
                          Go to Search
                        </Button>
                      </div>
                    </div>

                    {/* Step 2 */}
                    <div className="flex gap-4">
                      <div className="flex-shrink-0 w-8 h-8 bg-blue-500 text-white rounded-full flex items-center justify-center font-bold">
                        2
                      </div>
                      <div className="space-y-2 flex-1">
                        <h4 className="font-semibold text-base">Analyze the Paper</h4>
                        <p className="text-sm text-muted-foreground">
                          Once you have a paper, click "Analyze" to extract insights. The system will identify the research domain, assess complexity, extract key concepts, technologies, methodologies, and potential applications.
                        </p>
                        <Button 
                          variant="outline" 
                          size="sm"
                          onClick={() => setActiveTab('upload')}
                        >
                          Go to Upload
                        </Button>
                      </div>
                    </div>

                    {/* Step 3 */}
                    <div className="flex gap-4">
                      <div className="flex-shrink-0 w-8 h-8 bg-green-500 text-white rounded-full flex items-center justify-center font-bold">
                        3
                      </div>
                      <div className="space-y-2 flex-1">
                        <h4 className="font-semibold text-base">View Your Library</h4>
                        <p className="text-sm text-muted-foreground">
                          All analyzed papers are saved in your library for easy access. You can view details, see analysis results, and manage your collection at any time.
                        </p>
                        <Button 
                          variant="outline" 
                          size="sm"
                          onClick={() => setActiveTab('library')}
                        >
                          View Library {analyzedPapers.length > 0 && `(${analyzedPapers.length})`}
                        </Button>
                      </div>
                    </div>

                    {/* Step 4 */}
                    <div className="flex gap-4">
                      <div className="flex-shrink-0 w-8 h-8 bg-orange-500 text-white rounded-full flex items-center justify-center font-bold">
                        4
                      </div>
                      <div className="space-y-2 flex-1">
                        <h4 className="font-semibold text-base">Compare Papers (Two Ways)</h4>
                        <p className="text-sm text-muted-foreground">
                          <strong>Option 1:</strong> Upload any papers directly to compare them instantly - no individual analysis required!<br/>
                          <strong>Option 2:</strong> Compare papers from your library that you've already analyzed.
                        </p>
                        <div className="flex gap-2">
                          <Button 
                            variant="outline" 
                            size="sm"
                            onClick={() => setActiveTab('direct-compare')}
                            className="bg-purple-50 hover:bg-purple-100"
                          >
                            <GitCompare className="h-4 w-4 mr-2" />
                            Direct Compare
                          </Button>
                          {analyzedPapers.length >= 2 && (
                            <Button 
                              variant="outline" 
                              size="sm"
                              onClick={() => setActiveTab('library')}
                            >
                              Compare from Library
                            </Button>
                          )}
                        </div>
                      </div>
                    </div>
                  </div>
                </CardContent>
              </Card>

              {/* What You Get */}
              <Card className="border-2 bg-gradient-to-br from-slate-50 to-white dark:from-slate-950/20 dark:to-background">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Sparkles className="h-5 w-5 text-yellow-500" />
                    What You Get from Analysis
                  </CardTitle>
                  <CardDescription>Comprehensive insights extracted from each paper</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div className="space-y-3">
                      <div className="flex items-center gap-2">
                        <div className="w-8 h-8 bg-blue-100 dark:bg-blue-900/30 rounded-lg flex items-center justify-center">
                          <FileText className="h-4 w-4 text-blue-600 dark:text-blue-400" />
                        </div>
                        <h4 className="font-semibold text-sm">Basic Information</h4>
                      </div>
                      <ul className="space-y-2 ml-10">
                        <li className="flex items-start gap-2 text-sm text-muted-foreground">
                          <span className="text-green-500 mt-0.5">✓</span>
                          <span>Paper title</span>
                        </li>
                        <li className="flex items-start gap-2 text-sm text-muted-foreground">
                          <span className="text-green-500 mt-0.5">✓</span>
                          <span>Research domain (ML, NLP, CV, etc.)</span>
                        </li>
                        <li className="flex items-start gap-2 text-sm text-muted-foreground">
                          <span className="text-green-500 mt-0.5">✓</span>
                          <span>Complexity level (Beginner to Expert)</span>
                        </li>
                        <li className="flex items-start gap-2 text-sm text-muted-foreground">
                          <span className="text-green-500 mt-0.5">✓</span>
                          <span>Word count</span>
                        </li>
                      </ul>
                    </div>
                    
                    <div className="space-y-3">
                      <div className="flex items-center gap-2">
                        <div className="w-8 h-8 bg-purple-100 dark:bg-purple-900/30 rounded-lg flex items-center justify-center">
                          <Brain className="h-4 w-4 text-purple-600 dark:text-purple-400" />
                        </div>
                        <h4 className="font-semibold text-sm">Detailed Insights</h4>
                      </div>
                      <ul className="space-y-2 ml-10">
                        <li className="flex items-start gap-2 text-sm text-muted-foreground">
                          <span className="text-green-500 mt-0.5">✓</span>
                          <span>3-sentence summary</span>
                        </li>
                        <li className="flex items-start gap-2 text-sm text-muted-foreground">
                          <span className="text-green-500 mt-0.5">✓</span>
                          <span>Key concepts (top 15)</span>
                        </li>
                        <li className="flex items-start gap-2 text-sm text-muted-foreground">
                          <span className="text-green-500 mt-0.5">✓</span>
                          <span>Technologies and tools used</span>
                        </li>
                        <li className="flex items-start gap-2 text-sm text-muted-foreground">
                          <span className="text-green-500 mt-0.5">✓</span>
                          <span>Research methodologies</span>
                        </li>
                        <li className="flex items-start gap-2 text-sm text-muted-foreground">
                          <span className="text-green-500 mt-0.5">✓</span>
                          <span>Real-world applications</span>
                        </li>
                      </ul>
                    </div>
                  </div>
                </CardContent>
              </Card>

              {/* Current Statistics */}
              {analyzedPapers.length > 0 && (
                <Card>
                  <CardHeader>
                    <CardTitle>Your Statistics</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                      <div className="text-center">
                        <div className="text-3xl font-bold text-purple-500">{analyzedPapers.length}</div>
                        <div className="text-sm text-muted-foreground">Papers Analyzed</div>
                      </div>
                      <div className="text-center">
                        <div className="text-3xl font-bold text-blue-500">
                          {new Set(analyzedPapers.map(p => p.analysis?.domain)).size}
                        </div>
                        <div className="text-sm text-muted-foreground">Domains</div>
                      </div>
                      <div className="text-center">
                        <div className="text-3xl font-bold text-green-500">
                          {analyzedPapers.filter(p => p.analyzedAt).length}
                        </div>
                        <div className="text-sm text-muted-foreground">Recent</div>
                      </div>
                      <div className="text-center">
                        <div className="text-3xl font-bold text-orange-500">
                          {analyzedPapers.length >= 2 ? '✓' : '-'}
                        </div>
                        <div className="text-sm text-muted-foreground">Can Compare</div>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              )}
            </div>
          </TabsContent>

          {/* Search ArXiv Tab */}
          <TabsContent value="search">
            <Card>
              <CardHeader>
                <CardTitle>Search ArXiv Database</CardTitle>
                <CardDescription>
                  Search for research papers from the ArXiv repository
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="flex gap-2">
                  <Input
                    placeholder="Enter search query (e.g., 'machine learning', 'neural networks')"
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && handleSearchArxiv()}
                  />
                  <Button onClick={handleSearchArxiv} disabled={!searchQuery.trim()}>
                    <Search className="h-4 w-4 mr-2" />
                    Search
                  </Button>
                </div>

                {searchResults.length > 0 && (
                  <div className="space-y-4">
                    <h3 className="font-semibold text-lg">Search Results ({searchResults.length})</h3>
                    {searchResults.map((paper, index) => (
                      <Card key={index} className="hover:border-purple-300 transition-colors">
                        <CardContent className="p-4">
                          <div className="space-y-2">
                            <div className="flex items-start justify-between">
                              <h4 className="font-semibold text-sm flex-1">{paper.title}</h4>
                              <Badge variant="secondary" className="ml-2">{paper.year}</Badge>
                            </div>
                            <p className="text-xs text-muted-foreground">
                              {paper.authors?.slice(0, 3).join(', ')}
                              {paper.authors?.length > 3 && ` +${paper.authors.length - 3} more`}
                            </p>
                            <p className="text-sm text-muted-foreground line-clamp-3">
                              {paper.abstract}
                            </p>
                            <div className="flex gap-2 pt-2">
                              <Button 
                                size="sm" 
                                onClick={() => handleDownloadPaper(paper)}
                              >
                                <Download className="h-3 w-3 mr-1" />
                                Download
                              </Button>
                              <Button 
                                size="sm" 
                                variant="outline"
                                onClick={() => window.open(paper.url, '_blank')}
                              >
                                <Eye className="h-3 w-3 mr-1" />
                                View on ArXiv
                              </Button>
                            </div>
                          </div>
                        </CardContent>
                      </Card>
                    ))}
                  </div>
                )}
              </CardContent>
            </Card>
          </TabsContent>

          {/* Upload & Analyze Tab */}
          <TabsContent value="upload">
            <Card>
              <CardHeader>
                <CardTitle>Upload & Analyze PDF</CardTitle>
                <CardDescription>
                  Upload a research paper (PDF) for AI-powered analysis
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="border-2 border-dashed border-border rounded-lg p-8 text-center">
                  <Upload className="h-12 w-12 mx-auto mb-4 text-muted-foreground" />
                  <p className="text-sm text-muted-foreground mb-4">
                    {selectedFile ? selectedFile.name : 'Click to upload or drag and drop'}
                  </p>
                  <Input
                    type="file"
                    accept=".pdf"
                    onChange={handleFileUpload}
                    className="max-w-xs mx-auto"
                  />
                </div>

                {selectedFile && (
                  <Alert>
                    <FileCheck className="h-4 w-4" />
                    <AlertTitle>File Selected</AlertTitle>
                    <AlertDescription>
                      {selectedFile.name} ({(selectedFile.size / 1024 / 1024).toFixed(2)} MB)
                    </AlertDescription>
                  </Alert>
                )}

                <Button 
                  onClick={handleAnalyzeUpload} 
                  disabled={!selectedFile}
                  className="w-full"
                >
                  <Brain className="h-4 w-4 mr-2" />
                  Analyze Paper
                </Button>
              </CardContent>
            </Card>
          </TabsContent>

          {/* My Library Tab */}
          <TabsContent value="library">
            <Card>
              <CardHeader>
                <div className="flex items-center justify-between">
                  <div>
                    <CardTitle>My Library</CardTitle>
                    <CardDescription>
                      View and manage your analyzed research papers
                    </CardDescription>
                  </div>
                  {analyzedPapers.length >= 2 && (
                    <div className="flex items-center gap-2">
                      <Badge variant="outline" className="text-sm">
                        {selectedPapersForComparison.length} selected
                      </Badge>
                      <Button 
                        size="sm" 
                        variant="outline"
                        onClick={selectAllPapers}
                      >
                        Select All
                      </Button>
                      {selectedPapersForComparison.length > 0 && (
                        <>
                          <Button 
                            size="sm" 
                            variant="outline"
                            onClick={clearAllSelections}
                          >
                            Clear
                          </Button>
                          <Button 
                            size="sm" 
                            variant="default"
                            onClick={handleComparePapers}
                            disabled={selectedPapersForComparison.length < 2}
                            className="bg-purple-600 hover:bg-purple-700"
                          >
                            <GitCompare className="h-4 w-4 mr-2" />
                            Compare ({selectedPapersForComparison.length})
                          </Button>
                        </>
                      )}
                    </div>
                  )}
                </div>
              </CardHeader>
              <CardContent>
                {analyzedPapers.length === 0 ? (
                  <div className="text-center py-12">
                    <FileText className="h-16 w-16 mx-auto mb-4 text-muted-foreground" />
                    <p className="text-muted-foreground">No papers analyzed yet</p>
                    <Button 
                      className="mt-4"
                      onClick={() => setActiveTab('upload')}
                    >
                      <Upload className="h-4 w-4 mr-2" />
                      Analyze Your First Paper
                    </Button>
                  </div>
                ) : (
                  <div className="space-y-4">
                    {analyzedPapers.length >= 2 && (
                      <Alert>
                        <GitCompare className="h-4 w-4" />
                        <AlertTitle>Compare Papers</AlertTitle>
                        <AlertDescription>
                          Select 2 or more papers to compare them side-by-side and get AI-powered recommendations
                        </AlertDescription>
                      </Alert>
                    )}
                    
                    {analyzedPapers.map((paper) => (
                      <Card 
                        key={paper.id} 
                        className={`hover:border-purple-300 transition-colors ${
                          selectedPapersForComparison.includes(paper.id) 
                            ? 'border-purple-500 bg-purple-50 dark:bg-purple-950/20' 
                            : ''
                        }`}
                      >
                        <CardContent className="p-4">
                          <div className="flex items-start gap-4">
                            {/* Checkbox for comparison */}
                            {analyzedPapers.length >= 2 && (
                              <div className="flex items-start pt-1">
                                <input
                                  type="checkbox"
                                  checked={selectedPapersForComparison.includes(paper.id)}
                                  onChange={() => togglePaperSelection(paper.id)}
                                  className="w-4 h-4 cursor-pointer accent-purple-600"
                                />
                              </div>
                            )}
                            
                            <div className="flex-1 space-y-2">
                              <h4 className="font-semibold text-sm">{paper.filename}</h4>
                              <div className="flex gap-2 flex-wrap">
                                <Badge variant="secondary">
                                  {paper.analysis?.domain || 'Unknown Domain'}
                                </Badge>
                                <Badge variant="outline">
                                  {paper.analysis?.complexity || 'N/A'}
                                </Badge>
                                <Badge variant="outline" className="text-xs">
                                  <Clock className="h-3 w-3 mr-1" />
                                  {new Date(paper.analyzedAt).toLocaleDateString()}
                                </Badge>
                              </div>
                              <p className="text-xs text-muted-foreground line-clamp-2">
                                {paper.analysis?.summary}
                              </p>
                            </div>
                            <div className="flex gap-2 ml-4">
                              <Button 
                                size="sm" 
                                variant="outline"
                                onClick={() => handleViewPaper(paper)}
                              >
                                <Eye className="h-3 w-3" />
                              </Button>
                              <Button 
                                size="sm" 
                                variant="outline"
                                onClick={() => handleDeletePaper(paper.id)}
                              >
                                <Trash2 className="h-3 w-3" />
                              </Button>
                            </div>
                          </div>
                        </CardContent>
                      </Card>
                    ))}
                  </div>
                )}
              </CardContent>
            </Card>
          </TabsContent>

          {/* Direct Compare Tab - Upload papers specifically for comparison */}
          <TabsContent value="direct-compare">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <GitCompare className="h-5 w-5 text-purple-500" />
                  Compare Multiple Papers
                </CardTitle>
                <CardDescription>
                  Upload 2 or more papers to compare them directly. No need to analyze individually first!
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-6">
                {/* Upload Section */}
                <div className="space-y-4">
                  <div className="border-2 border-dashed border-purple-300 rounded-lg p-8 text-center hover:border-purple-500 transition-colors">
                    <Upload className="h-12 w-12 mx-auto mb-4 text-purple-500" />
                    <h3 className="font-semibold mb-2">Upload Papers for Comparison</h3>
                    <p className="text-sm text-muted-foreground mb-4">
                      Select 2 or more PDF files (minimum 2, no maximum limit)
                    </p>
                    <Input
                      type="file"
                      accept=".pdf"
                      multiple
                      onChange={handleMultipleFilesForComparison}
                      className="max-w-md mx-auto cursor-pointer"
                    />
                  </div>

                  {/* Selected Papers List */}
                  {papersForDirectComparison.length > 0 && (
                    <div className="space-y-4">
                      <div className="flex items-center justify-between">
                        <h4 className="font-semibold">
                          Selected Papers ({papersForDirectComparison.length})
                        </h4>
                        <Button 
                          variant="outline" 
                          size="sm"
                          onClick={clearComparisonPapers}
                        >
                          Clear All
                        </Button>
                      </div>

                      <div className="grid gap-3">
                        {papersForDirectComparison.map((file, index) => (
                          <Card key={index} className="bg-gradient-to-r from-purple-50 to-blue-50 dark:from-purple-950/20 dark:to-blue-950/20">
                            <CardContent className="p-4">
                              <div className="flex items-center justify-between">
                                <div className="flex items-center gap-3">
                                  <div className="w-10 h-10 bg-purple-500 rounded-lg flex items-center justify-center">
                                    <FileText className="h-5 w-5 text-white" />
                                  </div>
                                  <div>
                                    <p className="font-medium text-sm">{file.name}</p>
                                    <p className="text-xs text-muted-foreground">
                                      {(file.size / 1024 / 1024).toFixed(2)} MB
                                    </p>
                                  </div>
                                </div>
                                <Button
                                  variant="ghost"
                                  size="sm"
                                  onClick={() => removePaperFromComparison(index)}
                                >
                                  <Trash2 className="h-4 w-4 text-red-500" />
                                </Button>
                              </div>
                            </CardContent>
                          </Card>
                        ))}
                      </div>

                      {/* Compare Button */}
                      <div className="flex flex-col items-center gap-4 pt-4">
                        {papersForDirectComparison.length < 2 ? (
                          <Alert>
                            <AlertCircle className="h-4 w-4" />
                            <AlertTitle>Need More Papers</AlertTitle>
                            <AlertDescription>
                              Please select at least 2 papers to enable comparison
                            </AlertDescription>
                          </Alert>
                        ) : (
                          <>
                            <Alert>
                              <CheckCircle className="h-4 w-4" />
                              <AlertTitle>Ready to Compare!</AlertTitle>
                              <AlertDescription>
                                {papersForDirectComparison.length} papers selected. Click below to start comparison.
                              </AlertDescription>
                            </Alert>
                            <Button
                              size="lg"
                              onClick={handleDirectComparison}
                              disabled={uploadingForComparison}
                              className="w-full max-w-md bg-purple-600 hover:bg-purple-700"
                            >
                              {uploadingForComparison ? (
                                <>
                                  <Clock className="h-5 w-5 mr-2 animate-spin" />
                                  Analyzing & Comparing...
                                </>
                              ) : (
                                <>
                                  <GitCompare className="h-5 w-5 mr-2" />
                                  Compare {papersForDirectComparison.length} Papers
                                </>
                              )}
                            </Button>
                          </>
                        )}
                      </div>
                    </div>
                  )}

                  {/* Info Cards */}
                  {papersForDirectComparison.length === 0 && (
                    <div className="grid md:grid-cols-3 gap-4 mt-6">
                      <Card className="bg-gradient-to-br from-blue-50 to-white dark:from-blue-950/20 dark:to-background">
                        <CardContent className="p-4 text-center">
                          <div className="w-10 h-10 bg-blue-500 rounded-full flex items-center justify-center mx-auto mb-3">
                            <span className="text-white font-bold">1</span>
                          </div>
                          <h4 className="font-semibold text-sm mb-2">Select Papers</h4>
                          <p className="text-xs text-muted-foreground">
                            Choose 2 or more PDF files from your computer
                          </p>
                        </CardContent>
                      </Card>

                      <Card className="bg-gradient-to-br from-purple-50 to-white dark:from-purple-950/20 dark:to-background">
                        <CardContent className="p-4 text-center">
                          <div className="w-10 h-10 bg-purple-500 rounded-full flex items-center justify-center mx-auto mb-3">
                            <span className="text-white font-bold">2</span>
                          </div>
                          <h4 className="font-semibold text-sm mb-2">Auto-Analyze</h4>
                          <p className="text-xs text-muted-foreground">
                            System automatically analyzes all papers
                          </p>
                        </CardContent>
                      </Card>

                      <Card className="bg-gradient-to-br from-green-50 to-white dark:from-green-950/20 dark:to-background">
                        <CardContent className="p-4 text-center">
                          <div className="w-10 h-10 bg-green-500 rounded-full flex items-center justify-center mx-auto mb-3">
                            <span className="text-white font-bold">3</span>
                          </div>
                          <h4 className="font-semibold text-sm mb-2">Get Results</h4>
                          <p className="text-xs text-muted-foreground">
                            View detailed comparison and recommendations
                          </p>
                        </CardContent>
                      </Card>
                    </div>
                  )}
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Analysis Result Tab */}
          <TabsContent value="analysis-result">
            {analysisResult ? (
              <div className="space-y-6">
                {/* Title Card */}
                <Card className="bg-gradient-to-br from-purple-500/10 to-blue-500/10 border-purple-200">
                  <CardHeader>
                    <CardTitle className="text-xl">{analysisResult.title}</CardTitle>
                    <div className="flex gap-2 pt-2">
                      <Badge className="bg-purple-500">{analysisResult.domain}</Badge>
                      <Badge variant="secondary">{analysisResult.complexity}</Badge>
                      <Badge variant="outline">{analysisResult.word_count?.toLocaleString()} words</Badge>
                    </div>
                  </CardHeader>
                </Card>

                {/* Summary */}
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                      <FileText className="h-5 w-5" />
                      Summary
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <p className="text-muted-foreground">{analysisResult.summary}</p>
                  </CardContent>
                </Card>

                {/* Key Concepts */}
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                      <Layers className="h-5 w-5" />
                      Key Concepts
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="flex flex-wrap gap-2">
                      {analysisResult.key_concepts?.map((concept, index) => (
                        <Badge key={index} variant="secondary">
                          {concept}
                        </Badge>
                      ))}
                    </div>
                  </CardContent>
                </Card>

                {/* Technologies */}
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                      <Code2 className="h-5 w-5" />
                      Technologies & Tools
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="flex flex-wrap gap-2">
                      {analysisResult.technologies?.map((tech, index) => (
                        <Badge key={index} variant="outline" className="border-blue-300">
                          {tech}
                        </Badge>
                      ))}
                    </div>
                  </CardContent>
                </Card>

                {/* Methodologies */}
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                      <Brain className="h-5 w-5" />
                      Methodologies
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="flex flex-wrap gap-2">
                      {analysisResult.methodologies?.map((method, index) => (
                        <Badge key={index} variant="secondary" className="bg-purple-100">
                          {method}
                        </Badge>
                      ))}
                    </div>
                  </CardContent>
                </Card>

                {/* Applications */}
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                      <TrendingUp className="h-5 w-5" />
                      Applications
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="flex flex-wrap gap-2">
                      {analysisResult.applications?.map((app, index) => (
                        <Badge key={index} variant="outline" className="border-green-300">
                          {app}
                        </Badge>
                      ))}
                    </div>
                  </CardContent>
                </Card>
              </div>
            ) : (
              <Card>
                <CardContent className="text-center py-12">
                  <AlertCircle className="h-16 w-16 mx-auto mb-4 text-muted-foreground" />
                  <p className="text-muted-foreground">No analysis result available</p>
                </CardContent>
              </Card>
            )}
          </TabsContent>

          {/* Comparison Tab */}
          <TabsContent value="comparison">
            {comparisonResults ? (
              <div className="space-y-6">
                {/* Header with papers being compared */}
                <Card className="bg-gradient-to-br from-purple-50 to-blue-50 dark:from-purple-950/20 dark:to-blue-950/20 border-purple-200">
                  <CardHeader>
                    <div className="flex items-center justify-between">
                      <div>
                        <CardTitle className="flex items-center gap-2">
                          <GitCompare className="h-5 w-5" />
                          Paper Comparison Results
                        </CardTitle>
                        <CardDescription className="mt-2">
                          Comparing {comparisonResults.complexity_scores?.length || 0} papers
                        </CardDescription>
                      </div>
                      <Button 
                        variant="outline"
                        onClick={() => {
                          setActiveTab('library');
                          clearAllSelections();
                        }}
                      >
                        New Comparison
                      </Button>
                    </div>
                  </CardHeader>
                  <CardContent>
                    <div className="flex flex-wrap gap-2">
                      {comparisonResults.complexity_scores?.map((item, index) => (
                        <Badge key={index} variant="secondary" className="text-xs">
                          {item.filename}
                        </Badge>
                      ))}
                    </div>
                  </CardContent>
                </Card>

                <Card>
                  <CardContent className="space-y-6 pt-6">
                    {/* Complexity Comparison */}
                    <div>
                      <h3 className="font-semibold mb-3">Complexity Rankings</h3>
                      <div className="space-y-2">
                        {comparisonResults.complexity_scores?.map((item, index) => (
                          <div key={index} className="flex items-center justify-between p-3 bg-muted rounded-lg">
                            <div>
                              <span className="font-medium">{index + 1}. {item.filename}</span>
                            </div>
                            <Badge variant={index === 0 ? "default" : "secondary"}>
                              {item.complexity} (Score: {item.score})
                            </Badge>
                          </div>
                        ))}
                      </div>
                    </div>

                    {/* Technology Overlap */}
                    <div>
                      <h3 className="font-semibold mb-3">Common Technologies</h3>
                      <div className="flex flex-wrap gap-2">
                        {comparisonResults.technology_overlap?.map(([tech, count], index) => (
                          <Badge key={index} variant="outline">
                            {tech} <span className="ml-1 text-purple-500">({count})</span>
                          </Badge>
                        ))}
                      </div>
                    </div>

                    {/* Concept Overlap */}
                    <div>
                      <h3 className="font-semibold mb-3">Common Concepts</h3>
                      <div className="flex flex-wrap gap-2">
                        {comparisonResults.concept_overlap?.map(([concept, count], index) => (
                          <Badge key={index} variant="secondary">
                            {concept} <span className="ml-1 text-blue-500">({count})</span>
                          </Badge>
                        ))}
                      </div>
                    </div>

                    {/* Recommendation */}
                    <Card className="bg-gradient-to-br from-green-500/10 to-blue-500/10 border-green-200">
                      <CardHeader>
                        <CardTitle className="text-lg">Recommendation</CardTitle>
                      </CardHeader>
                      <CardContent className="space-y-4">
                        {comparisonResults.recommendation && (
                          <>
                            <div className="space-y-2">
                              <h4 className="font-semibold flex items-center gap-2">
                                🏆 Best Paper to Implement
                              </h4>
                              <div className="p-3 bg-green-100 dark:bg-green-900/20 rounded-lg">
                                <p className="font-medium">{comparisonResults.recommendation.best_paper?.filename}</p>
                                <div className="flex gap-2 mt-2">
                                  <Badge variant="default">
                                    Score: {comparisonResults.recommendation.best_paper?.score}/10
                                  </Badge>
                                  <Badge variant="secondary">
                                    {comparisonResults.recommendation.best_paper?.complexity}
                                  </Badge>
                                </div>
                              </div>
                            </div>

                            {comparisonResults.recommendation.reasons && (
                              <div className="space-y-2">
                                <h4 className="font-semibold">Reasons:</h4>
                                <ul className="list-disc list-inside space-y-1 text-sm text-muted-foreground">
                                  {comparisonResults.recommendation.reasons.map((reason, idx) => (
                                    <li key={idx}>{reason}</li>
                                  ))}
                                </ul>
                              </div>
                            )}

                            {comparisonResults.recommendation.runner_up && (
                              <div className="space-y-2">
                                <h4 className="font-semibold flex items-center gap-2">
                                  🥈 Runner-up
                                </h4>
                                <div className="p-3 bg-blue-100 dark:bg-blue-900/20 rounded-lg">
                                  <p className="font-medium">{comparisonResults.recommendation.runner_up.filename}</p>
                                  <div className="flex gap-2 mt-2">
                                    <Badge variant="outline">
                                      Score: {comparisonResults.recommendation.runner_up.score}/10
                                    </Badge>
                                    <Badge variant="outline">
                                      {comparisonResults.recommendation.runner_up.complexity}
                                    </Badge>
                                  </div>
                                </div>
                              </div>
                            )}
                          </>
                        )}
                      </CardContent>
                    </Card>

                    {/* Conclusion */}
                    <Card className="bg-gradient-to-br from-purple-500/10 to-pink-500/10 border-purple-200">
                      <CardHeader>
                        <CardTitle className="text-lg">Conclusion</CardTitle>
                      </CardHeader>
                      <CardContent>
                        <p className="text-muted-foreground whitespace-pre-line">
                          {typeof comparisonResults.conclusion === 'string' 
                            ? comparisonResults.conclusion 
                            : JSON.stringify(comparisonResults.conclusion, null, 2)}
                        </p>
                      </CardContent>
                    </Card>

                    {/* Visual Comparison Charts */}
                    {comparisonResults.chart_data && (
                      <Card className="bg-gradient-to-br from-cyan-500/10 to-teal-500/10 border-cyan-200">
                        <CardHeader>
                          <CardTitle className="text-lg flex items-center gap-2">
                            <TrendingUp className="h-5 w-5" />
                            Visual Comparison Charts
                          </CardTitle>
                          <CardDescription>
                            Interactive charts comparing different parameters across papers
                          </CardDescription>
                        </CardHeader>
                        <CardContent className="space-y-8">
                          {/* Summary Stats */}
                          {comparisonResults.chart_data.summary_stats && (
                            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                              <div className="p-4 bg-blue-100 dark:bg-blue-900/20 rounded-lg text-center">
                                <div className="text-2xl font-bold text-blue-600">
                                  {comparisonResults.chart_data.summary_stats.total_papers}
                                </div>
                                <div className="text-sm text-muted-foreground">Total Papers</div>
                              </div>
                              <div className="p-4 bg-purple-100 dark:bg-purple-900/20 rounded-lg text-center">
                                <div className="text-2xl font-bold text-purple-600">
                                  {comparisonResults.chart_data.summary_stats.total_technologies}
                                </div>
                                <div className="text-sm text-muted-foreground">Technologies</div>
                              </div>
                              <div className="p-4 bg-cyan-100 dark:bg-cyan-900/20 rounded-lg text-center">
                                <div className="text-2xl font-bold text-cyan-600">
                                  {comparisonResults.chart_data.summary_stats.total_concepts}
                                </div>
                                <div className="text-sm text-muted-foreground">Concepts</div>
                              </div>
                              <div className="p-4 bg-teal-100 dark:bg-teal-900/20 rounded-lg text-center">
                                <div className="text-2xl font-bold text-teal-600">
                                  {comparisonResults.chart_data.summary_stats.avg_word_count?.toLocaleString()}
                                </div>
                                <div className="text-sm text-muted-foreground">Avg Words</div>
                              </div>
                            </div>
                          )}

                          {/* Complexity Bar Chart */}
                          {comparisonResults.chart_data.complexity_bar_chart && (
                            <div className="space-y-3">
                              <h3 className="font-semibold text-base">
                                {comparisonResults.chart_data.complexity_bar_chart.title}
                              </h3>
                              <div className="space-y-2">
                                {comparisonResults.chart_data.complexity_bar_chart.labels?.map((label, idx) => {
                                  const value = comparisonResults.chart_data.complexity_bar_chart.data[idx];
                                  const maxValue = Math.max(...comparisonResults.chart_data.complexity_bar_chart.data);
                                  const percentage = (value / maxValue) * 100;
                                  const color = comparisonResults.chart_data.complexity_bar_chart.colors[idx];
                                  
                                  return (
                                    <div key={idx} className="space-y-1">
                                      <div className="flex justify-between text-sm">
                                        <span className="font-medium truncate pr-2">{label}</span>
                                        <span className="text-muted-foreground">Score: {value}</span>
                                      </div>
                                      <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-3">
                                        <div 
                                          className="h-3 rounded-full transition-all duration-500"
                                          style={{ 
                                            width: `${percentage}%`,
                                            backgroundColor: color
                                          }}
                                        />
                                      </div>
                                    </div>
                                  );
                                })}
                              </div>
                            </div>
                          )}

                          {/* Technology Chart */}
                          {comparisonResults.chart_data.technology_chart && (
                            <div className="space-y-3">
                              <h3 className="font-semibold text-base">
                                {comparisonResults.chart_data.technology_chart.title}
                              </h3>
                              <div className="space-y-2">
                                {comparisonResults.chart_data.technology_chart.labels?.map((label, idx) => {
                                  const value = comparisonResults.chart_data.technology_chart.data[idx];
                                  const maxValue = Math.max(...comparisonResults.chart_data.technology_chart.data);
                                  const percentage = (value / maxValue) * 100;
                                  
                                  return (
                                    <div key={idx} className="space-y-1">
                                      <div className="flex justify-between text-sm">
                                        <span className="font-medium">{label}</span>
                                        <span className="text-muted-foreground">{value} paper{value > 1 ? 's' : ''}</span>
                                      </div>
                                      <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2.5">
                                        <div 
                                          className="h-2.5 rounded-full transition-all duration-500"
                                          style={{ 
                                            width: `${percentage}%`,
                                            backgroundColor: comparisonResults.chart_data.technology_chart.color
                                          }}
                                        />
                                      </div>
                                    </div>
                                  );
                                })}
                              </div>
                            </div>
                          )}

                          {/* Concept Chart */}
                          {comparisonResults.chart_data.concept_chart && (
                            <div className="space-y-3">
                              <h3 className="font-semibold text-base">
                                {comparisonResults.chart_data.concept_chart.title}
                              </h3>
                              <div className="space-y-2">
                                {comparisonResults.chart_data.concept_chart.labels?.map((label, idx) => {
                                  const value = comparisonResults.chart_data.concept_chart.data[idx];
                                  const maxValue = Math.max(...comparisonResults.chart_data.concept_chart.data);
                                  const percentage = (value / maxValue) * 100;
                                  
                                  return (
                                    <div key={idx} className="space-y-1">
                                      <div className="flex justify-between text-sm">
                                        <span className="font-medium">{label}</span>
                                        <span className="text-muted-foreground">{value} paper{value > 1 ? 's' : ''}</span>
                                      </div>
                                      <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2.5">
                                        <div 
                                          className="h-2.5 rounded-full transition-all duration-500"
                                          style={{ 
                                            width: `${percentage}%`,
                                            backgroundColor: comparisonResults.chart_data.concept_chart.color
                                          }}
                                        />
                                      </div>
                                    </div>
                                  );
                                })}
                              </div>
                            </div>
                          )}

                          {/* Word Count Chart */}
                          {comparisonResults.chart_data.word_count_chart && (
                            <div className="space-y-3">
                              <h3 className="font-semibold text-base">
                                {comparisonResults.chart_data.word_count_chart.title}
                              </h3>
                              <div className="space-y-2">
                                {comparisonResults.chart_data.word_count_chart.labels?.map((label, idx) => {
                                  const value = comparisonResults.chart_data.word_count_chart.data[idx];
                                  const maxValue = Math.max(...comparisonResults.chart_data.word_count_chart.data);
                                  const percentage = (value / maxValue) * 100;
                                  
                                  return (
                                    <div key={idx} className="space-y-1">
                                      <div className="flex justify-between text-sm">
                                        <span className="font-medium truncate pr-2">{label}</span>
                                        <span className="text-muted-foreground">{value?.toLocaleString()} words</span>
                                      </div>
                                      <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2.5">
                                        <div 
                                          className="h-2.5 rounded-full transition-all duration-500"
                                          style={{ 
                                            width: `${percentage}%`,
                                            backgroundColor: comparisonResults.chart_data.word_count_chart.color
                                          }}
                                        />
                                      </div>
                                    </div>
                                  );
                                })}
                              </div>
                            </div>
                          )}

                          {/* Technology Count Chart */}
                          {comparisonResults.chart_data.tech_count_chart && (
                            <div className="space-y-3">
                              <h3 className="font-semibold text-base">
                                {comparisonResults.chart_data.tech_count_chart.title}
                              </h3>
                              <div className="space-y-2">
                                {comparisonResults.chart_data.tech_count_chart.labels?.map((label, idx) => {
                                  const value = comparisonResults.chart_data.tech_count_chart.data[idx];
                                  const maxValue = Math.max(...comparisonResults.chart_data.tech_count_chart.data);
                                  const percentage = (value / maxValue) * 100;
                                  
                                  return (
                                    <div key={idx} className="space-y-1">
                                      <div className="flex justify-between text-sm">
                                        <span className="font-medium truncate pr-2">{label}</span>
                                        <span className="text-muted-foreground">{value} technologies</span>
                                      </div>
                                      <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2.5">
                                        <div 
                                          className="h-2.5 rounded-full transition-all duration-500"
                                          style={{ 
                                            width: `${percentage}%`,
                                            backgroundColor: comparisonResults.chart_data.tech_count_chart.color
                                          }}
                                        />
                                      </div>
                                    </div>
                                  );
                                })}
                              </div>
                            </div>
                          )}

                          {/* Domain Pie Chart */}
                          {comparisonResults.chart_data.domain_pie_chart && (
                            <div className="space-y-3">
                              <h3 className="font-semibold text-base">
                                {comparisonResults.chart_data.domain_pie_chart.title}
                              </h3>
                              <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
                                {comparisonResults.chart_data.domain_pie_chart.labels?.map((label, idx) => {
                                  const value = comparisonResults.chart_data.domain_pie_chart.data[idx];
                                  const total = comparisonResults.chart_data.domain_pie_chart.data.reduce((a, b) => a + b, 0);
                                  const percentage = ((value / total) * 100).toFixed(1);
                                  const color = comparisonResults.chart_data.domain_pie_chart.colors[idx % comparisonResults.chart_data.domain_pie_chart.colors.length];
                                  
                                  return (
                                    <div 
                                      key={idx} 
                                      className="p-4 rounded-lg border-2"
                                      style={{ borderColor: color }}
                                    >
                                      <div className="flex items-center gap-2 mb-2">
                                        <div 
                                          className="w-4 h-4 rounded-full"
                                          style={{ backgroundColor: color }}
                                        />
                                        <span className="font-medium text-sm">{label}</span>
                                      </div>
                                      <div className="text-2xl font-bold" style={{ color }}>
                                        {percentage}%
                                      </div>
                                      <div className="text-xs text-muted-foreground">
                                        {value} paper{value > 1 ? 's' : ''}
                                      </div>
                                    </div>
                                  );
                                })}
                              </div>
                            </div>
                          )}

                          {/* Multi-Dimensional Comparison - Grouped Bar Chart */}
                          {comparisonResults.chart_data.recommendation_radar && (
                            <div className="space-y-4">
                              <h3 className="font-semibold text-base">
                                {comparisonResults.chart_data.recommendation_radar.title}
                              </h3>
                              
                              {/* Legend at top */}
                              <div className="flex flex-wrap gap-3 p-3 bg-muted/30 rounded-lg">
                                {comparisonResults.chart_data.recommendation_radar.papers?.map((paperData, idx) => (
                                  <div key={idx} className="flex items-center gap-2">
                                    <div className="w-3 h-3 rounded" style={{ 
                                      backgroundColor: ['#3b82f6', '#8b5cf6', '#06b6d4', '#10b981', '#f59e0b'][idx % 5] 
                                    }} />
                                    <span className="text-xs font-medium">
                                      Paper {idx + 1}: {paperData.paper.length > 25 ? paperData.paper.substring(0, 25) + '...' : paperData.paper}
                                    </span>
                                  </div>
                                ))}
                              </div>

                              {/* Grouped bar chart - All metrics in one view */}
                              <div className="space-y-4">
                                {comparisonResults.chart_data.recommendation_radar.papers?.[0] && 
                                  Object.keys(comparisonResults.chart_data.recommendation_radar.papers[0].scores).map((metric, metricIdx) => (
                                    <div key={metric} className="space-y-2">
                                      <h4 className="font-medium text-sm text-muted-foreground">{metric}</h4>
                                      
                                      {/* Horizontal grouped bars */}
                                      <div className="space-y-1.5">
                                        {comparisonResults.chart_data.recommendation_radar.papers.map((paperData, paperIdx) => {
                                          const score = paperData.scores[metric];
                                          const percentage = (score / 10) * 100;
                                          const paperColor = ['#3b82f6', '#8b5cf6', '#06b6d4', '#10b981', '#f59e0b'][paperIdx % 5];
                                          
                                          return (
                                            <div key={paperIdx} className="flex items-center gap-2">
                                              <span className="text-xs font-medium w-16 text-right">Paper {paperIdx + 1}</span>
                                              <div className="flex-1 bg-gray-200 dark:bg-gray-700 rounded-full h-6 relative">
                                                <div 
                                                  className="h-6 rounded-full transition-all duration-500 flex items-center justify-end pr-2"
                                                  style={{ 
                                                    width: `${percentage}%`,
                                                    backgroundColor: paperColor,
                                                    minWidth: '30px'
                                                  }}
                                                >
                                                  <span className="text-xs font-bold text-white">{score}/10</span>
                                                </div>
                                              </div>
                                            </div>
                                          );
                                        })}
                                      </div>
                                    </div>
                                  ))
                                }
                              </div>
                            </div>
                          )}
                        </CardContent>
                      </Card>
                    )}
                  </CardContent>
                </Card>
              </div>
            ) : (
              <Card>
                <CardContent className="text-center py-12">
                  <GitCompare className="h-16 w-16 mx-auto mb-4 text-muted-foreground" />
                  <p className="text-muted-foreground mb-4">
                    Compare multiple analyzed papers to find similarities and get recommendations
                  </p>
                  <Button onClick={handleComparePapers} disabled={analyzedPapers.length < 2}>
                    <GitCompare className="h-4 w-4 mr-2" />
                    Compare Papers
                  </Button>
                </CardContent>
              </Card>
            )}
          </TabsContent>
        </Tabs>
      </main>
    </div>
  );
};

export default PaperlyDashboard;
