import java.io.*;
import java.lang.reflect.*;
import java.util.*;
import tla2sany.drivers.SANY;
import tla2sany.modanalyzer.SpecObj;
import tla2sany.semantic.*;
import util.*;

/** Reads lines "FOLDER MODULE" and prints for each how many names TLC's parser knows in the module, and its variables in order. */
public class Names {
  public static void main(String[] none) throws Exception {
    PrintStream out = System.out, nowhere = new PrintStream(OutputStream.nullOutputStream());
    Field table = Context.class.getDeclaredField("table");
    table.setAccessible(true);
    BufferedReader lines = new BufferedReader(new InputStreamReader(System.in));
    for (String line; (line = lines.readLine()) != null; ) {
      String[] at = line.split(" ");
      String answer = "none";
      System.setOut(nowhere);
      try {
        String file = at[0] + "/" + at[1] + ".tla";
        SpecObj spec = new SpecObj(file, new SimpleFilenameToStream(at[0]));
        SANY.frontEndMain(spec, file, nowhere);
        ModuleNode module = spec.getExternalModuleTable().getRootModule();
        if (module != null && spec.getErrorLevel() == 0) {
          StringBuilder s = new StringBuilder("NAMES " + ((Hashtable<?, ?>) table.get(module.getContext())).size());
          for (OpDeclNode v : module.getVariableDecls()) s.append(" ").append(v.getName());
          answer = s.toString();
        }
      } catch (Throwable e) { answer = "none"; }
      out.println(answer);
      out.flush();
    }
  }
}
