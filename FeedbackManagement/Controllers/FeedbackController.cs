using FeedbackManagement.Models;
using Microsoft.AspNetCore.Mvc;

namespace FeedbackManagement.Controllers;

// FeedbackController - handles the Feedback Management module.
// In-memory list is used for storage (lab purpose); no database needed.
public class FeedbackController : Controller
{
    // In-memory store shared across requests (static for the lab demo).
    private static readonly List<Feedback> _feedbacks = new()
    {
        new Feedback { Id = 1, Name = "Rahul Verma",
            Email = "rahul@example.com", Rating = 5,
            Comments = "Very good teaching, lab sessions were clear and useful.",
            SubmittedOn = DateTime.Now.AddDays(-2) },
        new Feedback { Id = 2, Name = "Priya Patel",
            Email = "priya@example.com", Rating = 4,
            Comments = "Good course content. More practical examples would help.",
            SubmittedOn = DateTime.Now.AddDays(-1) }
    };
    private static int _nextId = 3;

    // GET: /Feedback - shows all submitted feedback (uses partial view per row)
    public IActionResult Index()
    {
        return View(_feedbacks.OrderByDescending(f => f.SubmittedOn).ToList());
    }

    // GET: /Feedback/Create - shows the empty feedback form
    public IActionResult Create()
    {
        return View(new Feedback());
    }

    // POST: /Feedback/Create - saves feedback only if ModelState is valid.
    // If validation fails, the same form is returned with error messages.
    [HttpPost]
    [ValidateAntiForgeryToken]
    public IActionResult Create(Feedback feedback)
    {
        if (!ModelState.IsValid)
        {
            // Validation failed - redisplay the form with messages.
            return View(feedback);
        }

        feedback.Id = _nextId++;
        feedback.SubmittedOn = DateTime.Now;
        _feedbacks.Add(feedback);

        TempData["Success"] = "Thank you! Your feedback has been submitted.";
        return RedirectToAction(nameof(ThankYou));
    }

    // GET: /Feedback/ThankYou - confirmation page after submission
    public IActionResult ThankYou()
    {
        return View();
    }
}
