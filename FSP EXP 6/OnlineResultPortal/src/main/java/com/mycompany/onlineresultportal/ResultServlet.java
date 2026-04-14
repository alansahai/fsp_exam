package com.mycompany.onlineresultportal;

import java.io.IOException;
import java.io.PrintWriter;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

@WebServlet(name="ResultServlet",urlPatterns={"/ResultServlet"})

public class ResultServlet extends HttpServlet{

protected void doPost(HttpServletRequest request,HttpServletResponse response)
throws ServletException,IOException{

response.setContentType("text/html;charset=UTF-8");

PrintWriter out=response.getWriter();

String name=request.getParameter("name");

int html=Integer.parseInt(request.getParameter("html"));
int css=Integer.parseInt(request.getParameter("css"));
int js=Integer.parseInt(request.getParameter("js"));

int total=html+css+js;

double average=total/3.0;

String grade;

if(average>=90)
grade="O (Outstanding)";
else if(average>=75)
grade="A (Very Good)";
else if(average>=60)
grade="B (Good)";
else if(average>=50)
grade="C (Pass)";
else
grade="RA (Reappear)";

out.println("<h2>Academic Performance Report</h2>");
out.println("Student Name: "+name);
out.println("<br>Total Marks: "+total);
out.println("<br>Average: "+average);
out.println("<br>Grade: "+grade);

}

}