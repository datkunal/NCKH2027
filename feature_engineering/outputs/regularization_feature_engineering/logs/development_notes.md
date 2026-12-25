# Development notes

During implementation, model execution completed before the reporting module
was finished; a later table-formatting error was corrected. These were export
errors, not substituted or fabricated experimental results. The final end-to-end
run completed successfully. Candidate CV-path convergence warnings in an earlier
run motivated a numerical-solver iteration limit of 50,000 and explicit rejection
of nonconverged CV candidates. Final selected outer fits converge and the complete
solver diagnostics are retained. Subsequent PDF formatting changes have a separate
report_render_receipt.json; numerical model results were unchanged.
