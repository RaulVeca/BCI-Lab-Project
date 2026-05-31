using Gtec.Chain.Common.Templates.Utilities;
using Gtec.UnityInterface;
using System.Diagnostics;
using System.Reflection;
using System.Text;
using System.Threading;
using UnityEngine;
using UnityEngine.Events;
using Debug = UnityEngine.Debug;

/// <summary>
/// Handles ERP class selections coming from the Unicorn ERPPipeline.
/// Hook OnClassificationSelection into the ERPPipeline's "On Class Selection" event in the Inspector.
/// </summary>
public class BCISelection : MonoBehaviour
{
    [Header("Per-class events (optional - wire up in Inspector)")]
    public UnityEvent onClass1Selected;
    public UnityEvent onClass2Selected;
    public UnityEvent onClass3Selected;
    public UnityEvent onClass4Selected;
    public UnityEvent onClass5Selected;

    [Header("Debug")]
    [SerializeField] private bool logSelections = true;

    private int sleepMs = 30000;

    private string class1Script = @"C:\Users\raulv\Downloads\New drona\New drona\Drone.py";
    private string class2Script = @"C:\Users\raulv\Downloads\New drona\New drona\DroneAlert.py";
    private string class3Script = @"C:\Users\raulv\Downloads\New drona\New drona\DroneDance.py";
    private string class4Script = @"C:\Users\raulv\Downloads\New drona\New drona\DroneFlip.py";
    private string class5Script = @"C:\Users\raulv\Downloads\New drona\New drona\DroneFollow.py";

    /// <summary>
    /// Called by ERPPipeline whenever the classifier picks a class.
    /// Signature must match: (ERPPipeline, ClassSelection).
    /// </summary>
    public void OnClassificationSelection(ERPPipeline erpPipeline, ClassSelection classSelection)
    {
        int selectedClass = (int)classSelection.Class;
        if (script_run == true)
            return;
        if (logSelections)
            Debug.Log($"[BCISelection] Class selected: {selectedClass}");
        script_run = true;
        switch (selectedClass)
        {
            case 1:
                HandleClass1();
                onClass1Selected?.Invoke();
                break;
            case 2:
                HandleClass2();
                onClass2Selected?.Invoke();
                break;
            case 3:
                HandleClass3();
                onClass3Selected?.Invoke();
                break;
            case 4:
                HandleClass4();
                onClass4Selected?.Invoke();
                break;
            case 5:
                HandleClass5();
                onClass5Selected?.Invoke();
                break;
            default:
                Debug.LogWarning($"[BCISelection] Unhandled class id: {selectedClass}");
                break;

        }
        script_run = false;
    }
    // --- Replace these with your own game logic ---
    private bool script_run = false;
    private void HandleClass1()
    {
        Debug.Log("Action for Class 1 triggered.");
        RunPython(class1Script);
        Thread.Sleep(sleepMs);
    }
    private void HandleClass2()
    {
        Debug.Log("Action for Class 2 triggered.");
        RunPython(class2Script);
        Thread.Sleep(sleepMs);
    }
    private void HandleClass3()
    {
        Debug.Log("Action for Class 3 triggered.");
        RunPython(class3Script);
        Thread.Sleep(sleepMs);
    }
    private void HandleClass4()
    {
        Debug.Log("Action for Class 4 triggered.");
        RunPython(class4Script);
        Thread.Sleep(sleepMs);
    }
    private void HandleClass5()
    {
        Debug.Log("Action for Class 5 triggered.");
        RunPython(class5Script);
        Thread.Sleep(sleepMs);
    }

    private void RunPython(string scriptPath)
    {
        Process.Start("python", $"\"{scriptPath}\"");
    }

    public void OnCalibrationResult(ERPParadigm erpParadigm, CalibrationResult calibrationResult)
    {

    }
}