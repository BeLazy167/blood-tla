// For levels.py: has TLC's parser check many folders in one process.
import java.io.*; import java.nio.file.*; import java.util.*;
import tla2sany.drivers.SANY; import tla2sany.modanalyzer.SpecObj; import util.SimpleFilenameToStream;
/** Levels LIST LIB: for each folder in the file LIST, "folder TAB 1 or 0 TAB errors": 1 when SANY refuses T.tla there. */
public class Levels {
  public static void main(String[] a) throws Exception {
    PrintStream out = System.out; 
    for (String d : Files.readAllLines(Paths.get(a[0]))) {
      ByteArrayOutputStream b = new ByteArrayOutputStream(); PrintStream p = new PrintStream(b); System.setOut(p); System.setErr(p);
      boolean bad = false; String why = "";
      try {
        SpecObj s = new SpecObj(d + "/T.tla", new SimpleFilenameToStream(new String[]{d, a[1]}));
        SANY.frontEndInitialize(); SANY.frontEndParse(s, p); SANY.frontEndSemanticAnalysis(s, p, true);
        bad = s.getParseErrors().isFailure() || s.getSemanticErrors() != null && s.getSemanticErrors().isFailure() || s.getErrorLevel() > 0;
      } catch (Throwable t) { bad = true; why = t.toString(); }
      p.flush(); String x = b.toString(); int i = x.indexOf("*** Errors"); if (i >= 0) why += x.substring(i, Math.min(x.length(), i + 260)).replaceAll("\\s+", " ");
      out.println(d + "\t" + (bad ? 1 : 0) + "\t" + why);
    }
  }
}
