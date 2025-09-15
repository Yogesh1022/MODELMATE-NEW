import React from "react";
import { Link } from "react-router-dom";
import { motion } from "framer-motion";
import { useTheme } from "next-themes";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { 
  Moon, 
  Sun, 
  Sparkles, 
  Code, 
  Database, 
  Shield, 
  Zap,
  BarChart3,
  Users,
  Globe,
  ArrowRight,
  CheckCircle
} from "lucide-react";

// Reusable animation variants
const fadeInUp = {
  hidden: { opacity: 0, y: 40 },
  visible: { opacity: 1, y: 0, transition: { duration: 0.7 } },
};

const staggerContainer = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: {
      staggerChildren: 0.2
    }
  }
};

function Landing() {
  const { theme, setTheme } = useTheme();

  return (
    <div className="min-h-screen bg-background text-foreground">
      
      {/* Navbar */}
      <motion.nav 
        className="sticky top-0 z-50 border-b bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60"
        initial={{ y: -60, opacity: 0 }}
        animate={{ y: 0, opacity: 1, transition: { duration: 0.6 } }}
      >
        <div className="container flex h-16 items-center justify-between px-4">
          <div className="flex items-center space-x-2">
            <Sparkles className="h-6 w-6 text-primary" />
            <h1 className="text-2xl font-bold text-primary">ModelMate</h1>
          </div>
          <div className="flex items-center space-x-4">
            <Button
              variant="ghost"
              size="icon"
              onClick={() => setTheme(theme === "dark" ? "light" : "dark")}
            >
              <Sun className="h-[1.2rem] w-[1.2rem] rotate-0 scale-100 transition-all dark:-rotate-90 dark:scale-0" />
              <Moon className="absolute h-[1.2rem] w-[1.2rem] rotate-90 scale-0 transition-all dark:rotate-0 dark:scale-100" />
              <span className="sr-only">Toggle theme</span>
            </Button>
            <Button asChild variant="ghost">
              <Link to="/login">Login</Link>
            </Button>
            <Button asChild>
              <Link to="/signup">
                Get Started
                <ArrowRight className="ml-2 h-4 w-4" />
              </Link>
            </Button>
          </div>
        </div>
      </motion.nav>

      {/* Hero Section */}
      <section className="container px-4 py-24">
        <motion.div 
          className="flex flex-col items-center text-center space-y-8"
          initial="hidden"
          animate="visible"
          variants={fadeInUp}
        >
          <Badge variant="outline" className="px-3 py-1">
            <Sparkles className="mr-2 h-3 w-3" />
            AI-Powered SDLC Assistant
          </Badge>
          
          <h1 className="text-4xl font-bold tracking-tighter sm:text-5xl md:text-6xl lg:text-7xl">
            Your Ultimate{" "}
            <span className="text-primary">Software Development</span>{" "}
            Companion
          </h1>
          
          <p className="mx-auto max-w-[700px] text-muted-foreground text-lg sm:text-xl">
            ModelMate helps students and developers generate, visualize, and manage 
            SDLC diagrams with ease. From idea to execution — powered by local AI.
          </p>
          
          <motion.div 
            className="flex flex-col sm:flex-row gap-4 pt-4"
            initial={{ scale: 0.8, opacity: 0 }}
            animate={{ scale: 1, opacity: 1, transition: { duration: 0.6, delay: 0.3 } }}
          >
            <Button asChild size="lg" className="text-lg px-8">
              <Link to="/signup">
                Start Building Free
                <ArrowRight className="ml-2 h-5 w-5" />
              </Link>
            </Button>
            <Button asChild variant="outline" size="lg" className="text-lg px-8">
              <Link to="/login">Sign In</Link>
            </Button>
          </motion.div>
        </motion.div>
      </section>

      {/* Stats Section */}
      <section className="container px-4 py-16">
        <motion.div 
          className="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-4xl mx-auto"
          initial="hidden"
          whileInView="visible"
          variants={staggerContainer}
          viewport={{ once: true }}
        >
          {[
            { number: "80+", text: "Projects Supported", color: "text-primary", icon: Code },
            { number: "8+", text: "Project Categories", color: "text-primary", icon: Database },
            { number: "24/7", text: "AI Assistant Support", color: "text-primary", icon: Zap },
          ].map((stat, i) => {
            const IconComponent = stat.icon;
            return (
              <motion.div key={i} variants={fadeInUp}>
                <Card className="text-center hover:shadow-lg transition-shadow">
                  <CardHeader className="pb-2">
                    <IconComponent className="h-8 w-8 mx-auto text-primary mb-2" />
                    <CardTitle className={`text-3xl font-bold ${stat.color}`}>
                      {stat.number}
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <p className="text-muted-foreground">{stat.text}</p>
                  </CardContent>
                </Card>
              </motion.div>
            );
          })}
        </motion.div>
      </section>

      {/* Features Section */}
      <section className="container px-4 py-16">
        <motion.div
          initial="hidden"
          whileInView="visible"
          variants={staggerContainer}
          viewport={{ once: true }}
          className="max-w-6xl mx-auto"
        >
          <motion.div variants={fadeInUp} className="text-center mb-12">
            <h2 className="text-3xl font-bold tracking-tighter sm:text-4xl mb-4">
              Why Choose ModelMate?
            </h2>
            <p className="text-muted-foreground text-lg max-w-2xl mx-auto">
              Powerful features designed specifically for students and developers
            </p>
          </motion.div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {[
              { 
                title: "Auto Diagram Generation", 
                desc: "Generate Class, Sequence, and Use Case diagrams instantly from natural language prompts.",
                icon: BarChart3
              },
              { 
                title: "Smart Dataset + AI", 
                desc: "Uses pre-built dataset + local AI (Ollama) for accurate, cost-free, and offline-capable diagrams.",
                icon: Database
              },
              { 
                title: "Student-Friendly", 
                desc: "Designed for students — simple, lightweight, and free to use without costly API keys.",
                icon: Users
              },
            ].map((feat, i) => {
              const IconComponent = feat.icon;
              return (
                <motion.div key={i} variants={fadeInUp}>
                  <Card className="h-full hover:shadow-lg transition-shadow">
                    <CardHeader>
                      <IconComponent className="h-8 w-8 text-primary mb-2" />
                      <CardTitle className="text-xl">{feat.title}</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <CardDescription className="text-base">
                        {feat.desc}
                      </CardDescription>
                    </CardContent>
                  </Card>
                </motion.div>
              );
            })}
          </div>
        </motion.div>
      </section>

      {/* Workflow Section */}
      <section className="container px-4 py-16 bg-muted/50">
        <motion.div
          initial="hidden"
          whileInView="visible"
          variants={staggerContainer}
          viewport={{ once: true }}
          className="max-w-5xl mx-auto"
        >
          <motion.div variants={fadeInUp} className="text-center mb-12">
            <h2 className="text-3xl font-bold tracking-tighter sm:text-4xl mb-4">
              How It Works
            </h2>
            <p className="text-muted-foreground text-lg">
              Simple 3-step process to get your diagrams
            </p>
          </motion.div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {[
              { 
                step: "1", 
                title: "Enter Prompt", 
                desc: "Type your project requirement in natural language.",
                icon: Code
              },
              { 
                step: "2", 
                title: "Dataset + AI", 
                desc: "We check the dataset; if not found, generate using local AI.",
                icon: Database
              },
              { 
                step: "3", 
                title: "Get Diagram", 
                desc: "Visualize your diagram instantly, export or edit further.",
                icon: CheckCircle
              },
            ].map((wf, i) => {
              const IconComponent = wf.icon;
              return (
                <motion.div key={i} variants={fadeInUp}>
                  <Card className="text-center h-full">
                    <CardHeader>
                      <div className="mx-auto w-12 h-12 bg-primary text-primary-foreground rounded-full flex items-center justify-center text-xl font-bold mb-4">
                        {wf.step}
                      </div>
                      <IconComponent className="h-8 w-8 mx-auto text-primary mb-2" />
                      <CardTitle>{wf.title}</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <CardDescription className="text-base">
                        {wf.desc}
                      </CardDescription>
                    </CardContent>
                  </Card>
                </motion.div>
              );
            })}
          </div>
        </motion.div>
      </section>

      {/* CTA Section */}
      <section className="container px-4 py-24">
        <motion.div 
          className="text-center space-y-8 max-w-3xl mx-auto"
          initial="hidden"
          whileInView="visible"
          variants={fadeInUp}
          viewport={{ once: true }}
        >
          <h2 className="text-3xl font-bold tracking-tighter sm:text-4xl">
            Ready to Transform Your Development Process?
          </h2>
          <p className="text-muted-foreground text-lg">
            Join thousands of students and developers who are already using ModelMate 
            to streamline their SDLC workflow.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Button asChild size="lg" className="text-lg px-8">
              <Link to="/signup">
                Start Free Today
                <ArrowRight className="ml-2 h-5 w-5" />
              </Link>
            </Button>
            <Button asChild variant="outline" size="lg" className="text-lg px-8">
              <Link to="/login">
                Sign In
                <Globe className="ml-2 h-5 w-5" />
              </Link>
            </Button>
          </div>
        </motion.div>
      </section>

      {/* Footer */}
      <footer className="border-t bg-muted/50">
        <div className="container px-4 py-8">
          <motion.div 
            className="text-center space-y-4"
            initial={{ opacity: 0 }}
            whileInView={{ opacity: 1 }}
            transition={{ duration: 0.8 }}
            viewport={{ once: true }}
          >
            <div className="flex items-center justify-center space-x-2 mb-4">
              <Sparkles className="h-5 w-5 text-primary" />
              <span className="font-semibold text-lg">ModelMate</span>
            </div>
            <p className="text-sm text-muted-foreground">
              © 2025 ModelMate. Built for Students • Free • Open • Intelligent
            </p>
          </motion.div>
        </div>
      </footer>
    </div>
  );
}

export default Landing;
