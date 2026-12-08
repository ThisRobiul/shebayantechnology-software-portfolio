# User Roles · Booking & Reservation System

## Role permissions

| Role label | Permitted work | Boundary |
| --- | --- | --- |
| Guest | requests and changes their own booking | Assigned scope and permitted operation only |
| Scheduler | controls resource availability | Assigned scope and permitted operation only |
| Admin | maintains cancellation and timezone policies | Assigned scope and permitted operation only |

Apply tenant or team scope to queries and enforce record-level assignment in the service. Verify permissions after transfers or role changes. UI visibility supports comprehension, and server authorization controls access.
