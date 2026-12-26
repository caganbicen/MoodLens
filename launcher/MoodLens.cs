using System;
using System.IO;
using System.IO.Compression;
using System.Net;
using System.Net.Sockets;
using System.Diagnostics;
using System.Threading;
using System.Text;

class MoodLens {
    const string Runtime = "runtime";
    static void Setup() {
        if (File.Exists(@"runtime\python.exe") && File.Exists(@"runtime\hazir.txt")) return;
        if (!Directory.Exists("packages")) throw new Exception("packages klasörü bulunamadı. ZIP dosyasını tamamen ayıklayın.");
        Console.WriteLine("İlk kurulum yapılıyor. Lütfen bu pencereyi kapatmayın.");
        string target = Path.GetFullPath(Runtime) + Path.DirectorySeparatorChar;
        Directory.CreateDirectory(target);
        var parts=Directory.GetFiles("packages","runtime-*.bin");
        Array.Sort(parts,StringComparer.Ordinal);
        if(parts.Length!=8) throw new Exception("Sekiz kurulum parçasının tamamı gerekli.");
        string temp=Path.Combine(target,"kurulum.tmp");
        using(var output=File.Create(temp)) {
            foreach(var part in parts) using(var input=File.OpenRead(part)) input.CopyTo(output);
        }
        using(var archive = ZipFile.OpenRead(temp)) {
            int i=0;
            foreach(var entry in archive.Entries) {
                string file = Path.GetFullPath(Path.Combine(target,entry.FullName));
                if(!file.StartsWith(target,StringComparison.OrdinalIgnoreCase)) throw new Exception("Geçersiz dosya yolu.");
                Directory.CreateDirectory(Path.GetDirectoryName(file));
                if(entry.Name.Length>0) entry.ExtractToFile(file,true);
                if(++i%100==0) Console.Write("\rKurulum  %{0}   ",100*i/archive.Entries.Count);
            }
        }
        File.Delete(temp);
        File.WriteAllText(@"runtime\hazir.txt","MoodLens");
        Console.WriteLine("\rKurulum tamamlandı.    ");
    }
    static Process Run(string args) {
        var start=new ProcessStartInfo(Path.GetFullPath(@"runtime\python.exe"),"-B "+args);
        start.UseShellExecute=false;
        return Process.Start(start);
    }
    static int Main(string[] args) {
        bool test=args.Length>0 && args[0]=="--test";
        bool check=args.Length>0 && args[0]=="--check";
        try {
            Console.OutputEncoding=Encoding.UTF8;
            Console.Title="MoodLens";
            Directory.SetCurrentDirectory(AppDomain.CurrentDomain.BaseDirectory);
            if(!File.Exists("app.py")) throw new Exception("app.py bulunamadı. ZIP dosyasının tamamını ayıklayın.");
            Setup();
            if(test) {
                var tests=Run("-m unittest test_app -v");
                tests.WaitForExit();
                return tests.ExitCode;
            }
            var socket=new TcpListener(IPAddress.Loopback,0);
            socket.Start();
            int port=((IPEndPoint)socket.LocalEndpoint).Port;
            socket.Stop();
            string url="http://127.0.0.1:"+port;
            Console.WriteLine("MoodLens açılıyor. Kullanırken bu pencereyi açık tutun.");
            var server=Run("-m streamlit run app.py --server.address 127.0.0.1 --server.headless true --server.fileWatcherType none --server.port "+port);
            for(int i=0;i<240 && !server.HasExited;i++) {
                Thread.Sleep(250);
                try {
                    var request=WebRequest.Create(url+"/_stcore/health");
                    request.Proxy=null; request.Timeout=800;
                    using(var response=request.GetResponse()) {}
                } catch(WebException) {continue;}
                Console.WriteLine("Hazır. "+url);
                if(check) {server.Kill(); server.WaitForExit(); return 0;}
                try {Process.Start(new ProcessStartInfo(url){UseShellExecute=true});}
                catch {Console.WriteLine("Adresi tarayıcınıza yapıştırın.");}
                Console.WriteLine("Durdurmak için bu pencereyi kapatın.");
                server.WaitForExit();
                return server.ExitCode;
            }
            if(!server.HasExited) server.Kill();
            throw new Exception("Sunucu açılamadı. Klasörü kısa bir yola taşıyıp yeniden deneyin.");
        } catch(Exception ex) {
            Console.WriteLine("Hata: "+ex.Message);
            if(!test && !check) {Console.WriteLine("Çıkmak için Enter'a basın.");Console.ReadLine();}
            return 1;
        }
    }
}
