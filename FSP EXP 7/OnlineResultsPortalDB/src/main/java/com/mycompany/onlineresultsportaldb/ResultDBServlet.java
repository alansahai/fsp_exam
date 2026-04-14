import java.io.IOException;
import java.io.PrintWriter;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

@WebServlet("/ResultDBServlet")
public class ResultDBServlet extends HttpServlet {
    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();
        
        String name = request.getParameter("name");
        int html = Integer.parseInt(request.getParameter("html"));
        int css = Integer.parseInt(request.getParameter("css"));
        int js = Integer.parseInt(request.getParameter("js"));
        
        int total = html + css + js;
        int average = total / 3;
        String grade = (average >= 90) ? "A" : (average >= 75) ? "B" : (average >= 60) ? "C" : "D";

        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
            Connection con = DriverManager.getConnection("jdbc:mysql://localhost:3306/resultdb", "root", "");
            
            PreparedStatement ps = con.prepareStatement(
                "INSERT INTO student_result (name, html, css, js, total, average, grade) VALUES (?, ?, ?, ?, ?, ?, ?)"
            );
            ps.setString(1, name);
            ps.setInt(2, html);
            ps.setInt(3, css);
            ps.setInt(4, js);
            ps.setInt(5, total);
            ps.setInt(6, average);
            ps.setString(7, grade);
            
            ps.executeUpdate();

            out.println("<html><body><center>");
            out.println("<h2 style='color:green;'>Result Stored Successfully</h2>");
            out.println("<p><b>Student:</b> " + name + "</p>");
            out.println("<p><b>Grade:</b> " + grade + "</p>");
            out.println("<a href='result.html'>Back to Form</a>");
            out.println("</center></body></html>");
            
            con.close();
        } catch (Exception e) {
            out.println("<p style='color:red;'>Error: " + e.getMessage() + "</p>");
        }
    }
}