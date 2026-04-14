import java.io.IOException;
import java.io.PrintWriter;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.Cookie;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

@WebServlet("/VisitorCountServlet")
public class VisitorCountServlet extends HttpServlet {
    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        
        response.setContentType("text/html;charset=UTF-8");
        PrintWriter out = response.getWriter();
        
        int count = 0;
        Cookie[] cookies = request.getCookies();
        
        // Check for existing visitCount cookie
        if (cookies != null) {
            for (Cookie c : cookies) {
                if (c.getName().equals("visitCount")) {
                    count = Integer.parseInt(c.getValue());
                    break;
                }
            }
        }
        
        // Increment count and update cookie
        count++;
        Cookie visitCookie = new Cookie("visitCount", String.valueOf(count));
        visitCookie.setMaxAge(60 * 60 * 24); // Persistent for 1 day
        response.addCookie(visitCookie);

        // Professional UI Rendering
        out.println("<!DOCTYPE html>");
        out.println("<html><head>");
        out.println("<title>Visitor Tracker</title>");
        out.println("<style>");
        out.println("body { font-family: 'Segoe UI', sans-serif; background-color: #f0f2f5; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }");
        out.println(".card { background: white; padding: 40px; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.1); text-align: center; border-bottom: 5px solid #007bff; }");
        out.println(".count-circle { background: #007bff; color: white; width: 80px; height: 80px; line-height: 80px; border-radius: 50%; font-size: 2em; margin: 20px auto; font-weight: bold; }");
        out.println("footer { margin-top: 20px; font-size: 13px; color: #666; border-top: 1px solid #eee; padding-top: 10px; }");
        out.println("</style></head><body>");
        
        out.println("<div class='card'>");
        out.println("<h2 style='color:#333;'>Welcome Back!</h2>");
        out.println("<p>You have visited this page</p>");
        out.println("<div class='count-circle'>" + count + "</div>");
        out.println("<p>time(s)</p>");
        
        out.println("<footer>");
        out.println("Developed by **Alan S** (71382302010)");
        out.println("</footer>");
        out.println("</div>");
        
        out.println("</body></html>");
    }
}