package com.example.health;
import org.springframework.http.*;
import org.springframework.web.bind.annotation.*;
import java.time.Instant;
import java.util.Map;
import java.util.concurrent.atomic.AtomicBoolean;
@RestController
@RequestMapping("/api")
public class HealthController {
 private final AtomicBoolean dependencyAvailable=new AtomicBoolean(true);
 @GetMapping("/health")
 public ResponseEntity<Map<String,Object>> health(){
  boolean up=dependencyAvailable.get();
  Map<String,Object> body=Map.of("service","cloud-health-service","status",up?"UP":"DEGRADED","dependency",up?"AVAILABLE":"UNAVAILABLE","timestamp",Instant.now().toString());
  return ResponseEntity.status(up?HttpStatus.OK:HttpStatus.SERVICE_UNAVAILABLE).body(body);
 }
 @GetMapping("/info")
 public Map<String,Object> info(){return Map.of("application","Cloud Monitoring and Recovery Demo","version","1.0.0","timestamp",Instant.now().toString());}
 // Demo-only fault injection. Protect or remove this endpoint in real deployments.
 @PostMapping("/demo/dependency")
 public Map<String,Object> setDependency(@RequestParam boolean available){
  dependencyAvailable.set(available);
  return Map.of("dependencyAvailable",available,"message","Demo dependency state updated");
 }
}
