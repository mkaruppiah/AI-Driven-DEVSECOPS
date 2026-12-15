package devsecops.release

import rego.v1

default allow := false

allow if {
    input.tests_passed == true
    input.retest_passed == true
    input.human_approval == true
    input.critical_findings == 0
    input.high_findings == 0
    input.confirmed_secrets == 0
}

deny contains "automated tests failed or missing" if { input.tests_passed != true }
deny contains "security retest failed or missing" if { input.retest_passed != true }
deny contains "human approval missing" if { input.human_approval != true }
deny contains "critical findings remain" if { input.critical_findings > 0 }
deny contains "high findings remain" if { input.high_findings > 0 }
deny contains "confirmed secrets remain" if { input.confirmed_secrets > 0 }
