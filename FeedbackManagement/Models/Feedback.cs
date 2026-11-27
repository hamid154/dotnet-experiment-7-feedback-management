using System.ComponentModel.DataAnnotations;

namespace FeedbackManagement.Models;

// Feedback model - one record per submitted feedback.
// Data Annotations provide both server-side and client-side validation.
public class Feedback
{
    public int Id { get; set; }

    [Required(ErrorMessage = "Name is required.")]
    [StringLength(50, MinimumLength = 3,
        ErrorMessage = "Name must be between 3 and 50 characters.")]
    [Display(Name = "Your Name")]
    public string Name { get; set; } = "";

    [Required(ErrorMessage = "Email is required.")]
    [EmailAddress(ErrorMessage = "Enter a valid email address.")]
    [Display(Name = "Email Address")]
    public string Email { get; set; } = "";

    [Required(ErrorMessage = "Please select a rating.")]
    [Range(1, 5, ErrorMessage = "Rating must be between 1 and 5.")]
    [Display(Name = "Rating (1-5)")]
    public int Rating { get; set; }

    [Required(ErrorMessage = "Comments are required.")]
    [StringLength(500, MinimumLength = 10,
        ErrorMessage = "Comments must be between 10 and 500 characters.")]
    [Display(Name = "Your Comments")]
    public string Comments { get; set; } = "";

    [Display(Name = "Submitted On")]
    public DateTime SubmittedOn { get; set; } = DateTime.Now;
}
